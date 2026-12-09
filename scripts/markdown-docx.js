/**
 * markdown-docx.js: turn a Markdown document into docx paragraphs.
 *
 * Used by build-docx.js when a spec has "markdown" instead of "videos", so
 * text documents (Plot Reel analyses, Breakdown playbooks, combined
 * compendiums) get Word output from the same builder and the same `docx`
 * module, with no extra dependency.
 *
 * Supported: ATX headings (# to ####), paragraphs, **bold**, *italic*,
 * `code`, [links](url) and internal [links](#anchor), bullet and numbered
 * lists, pipe tables, fenced code blocks (kept monospaced, for ASCII
 * diagrams), block quotes, horizontal rules, and images on a line of their
 * own (![alt](relative/or/absolute.jpg), as written by spec_to_md.py). A "Contents" list of
 * internal links becomes clickable in Word.
 */

'use strict';

const HEADING_RE = /^(#{1,6})\s+(.*?)\s*#*\s*$/;
const FENCE_RE = /^\s*(```|~~~)/;
const TABLE_SEP_RE = /^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$/;
const BULLET_RE = /^(\s*)[-*+]\s+(.*)$/;
const NUMBER_RE = /^(\s*)(\d+)[.)]\s+(.*)$/;

function stripInline(text) {
  return String(text)
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/(\*\*|__|\*|_|`)/g, '')
    .trim();
}

// GitHub-style heading anchor, unique within one document.
function anchorFor(text, seen) {
  let base = stripInline(text).toLowerCase().replace(/[^\p{L}\p{N}_\- ]/gu, '').trim().replace(/ /g, '-');
  if (!base) base = 'section';
  const count = seen.get(base) || 0;
  seen.set(base, count + 1);
  return count === 0 ? base : `${base}-${count}`;
}

// Word bookmark names: letters, digits and underscores, at most 40 characters,
// starting with a letter.
function bookmarkName(anchor) {
  const cleaned = anchor.normalize('NFKD').replace(/[^A-Za-z0-9_]/g, '_');
  return ('h_' + cleaned).slice(0, 40);
}

// Split one line of Markdown into styled pieces.
function inlinePieces(text) {
  const pieces = [];
  const re = /(\*\*([^*]+)\*\*|__([^_]+)__|\*([^*\s][^*]*)\*|_([^_\s][^_]*)_|`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\))/g;
  let last = 0;
  let match;
  while ((match = re.exec(text)) !== null) {
    if (match.index > last) pieces.push({ text: text.slice(last, match.index) });
    if (match[2] !== undefined || match[3] !== undefined) {
      for (const inner of inlinePieces(match[2] !== undefined ? match[2] : match[3])) {
        pieces.push({ ...inner, bold: true });
      }
    } else if (match[4] !== undefined || match[5] !== undefined) {
      for (const inner of inlinePieces(match[4] !== undefined ? match[4] : match[5])) {
        pieces.push({ ...inner, italics: true });
      }
    } else if (match[6] !== undefined) {
      pieces.push({ text: match[6], code: true });
    } else {
      pieces.push({ text: stripInline(match[7]), link: match[8] });
    }
    last = re.lastIndex;
  }
  if (last < text.length) pieces.push({ text: text.slice(last) });
  return pieces;
}

function parseBlocks(markdown) {
  const lines = String(markdown).replace(/\r\n?/g, '\n').split('\n');
  const blocks = [];
  let i = 0;
  const isTableRow = (line) => /^\s*\|.*\|\s*$/.test(line);
  const splitRow = (line) => line.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map((c) => c.trim());

  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i += 1; continue; }

    if (FENCE_RE.test(line)) {
      const body = [];
      i += 1;
      while (i < lines.length && !FENCE_RE.test(lines[i])) { body.push(lines[i]); i += 1; }
      i += 1;
      blocks.push({ type: 'code', lines: body });
      continue;
    }
    const image = /^\s*!\[([^\]]*)\]\(([^)]+)\)\s*$/.exec(line);
    if (image) {
      blocks.push({ type: 'image', alt: image[1], src: image[2] });
      i += 1;
      continue;
    }
    const heading = HEADING_RE.exec(line);
    if (heading) {
      blocks.push({ type: 'heading', level: heading[1].length, text: heading[2] });
      i += 1;
      continue;
    }
    if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)) {
      blocks.push({ type: 'rule' });
      i += 1;
      continue;
    }
    if (isTableRow(line) && i + 1 < lines.length && TABLE_SEP_RE.test(lines[i + 1])) {
      const header = splitRow(line);
      const rows = [];
      i += 2;
      while (i < lines.length && isTableRow(lines[i])) { rows.push(splitRow(lines[i])); i += 1; }
      blocks.push({ type: 'table', header, rows });
      continue;
    }
    if (BULLET_RE.test(line) || NUMBER_RE.test(line)) {
      const items = [];
      while (i < lines.length && (BULLET_RE.test(lines[i]) || NUMBER_RE.test(lines[i]))) {
        const b = BULLET_RE.exec(lines[i]);
        const n = NUMBER_RE.exec(lines[i]);
        const indent = (b ? b[1] : n[1]).replace(/\t/g, '  ').length;
        items.push({
          level: Math.min(Math.floor(indent / 2), 3),
          number: n ? n[2] : null,
          text: b ? b[2] : n[3],
        });
        i += 1;
        // Continuation lines of the same item.
        while (i < lines.length && /^\s{2,}\S/.test(lines[i])
               && !BULLET_RE.test(lines[i]) && !NUMBER_RE.test(lines[i])) {
          items[items.length - 1].text += ' ' + lines[i].trim();
          i += 1;
        }
      }
      blocks.push({ type: 'list', items });
      continue;
    }
    if (/^\s*>/.test(line)) {
      const body = [];
      while (i < lines.length && /^\s*>/.test(lines[i])) { body.push(lines[i].replace(/^\s*>\s?/, '')); i += 1; }
      blocks.push({ type: 'quote', text: body.join(' ').trim() });
      continue;
    }
    const para = [];
    while (i < lines.length && lines[i].trim() && !HEADING_RE.test(lines[i]) && !FENCE_RE.test(lines[i])
           && !BULLET_RE.test(lines[i]) && !NUMBER_RE.test(lines[i]) && !/^\s*>/.test(lines[i])
           && !(isTableRow(lines[i]) && i + 1 < lines.length && TABLE_SEP_RE.test(lines[i + 1]))) {
      para.push(lines[i].trim());
      i += 1;
    }
    blocks.push({ type: 'paragraph', text: para.join(' ') });
  }
  return blocks;
}

function buildMarkdownChildren(docx, markdown, options) {
  const fs = require('fs');
  const path = require('path');
  const baseDir = (options && options.baseDir) || process.cwd();
  const jpegSize = (options && options.jpegSize) || (() => null);
  const breakLevel = options && Number.isInteger(options.pageBreakBeforeLevel) ? options.pageBreakBeforeLevel : 0;
  let headingCount = 0;
  const {
    Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle,
    HeadingLevel, ExternalHyperlink, InternalHyperlink, Bookmark, ShadingType,
  } = docx;
  const FONT = 'Arial';
  const blocks = parseBlocks(markdown);

  // First pass: give every heading an anchor, so links to later headings work.
  const seen = new Map();
  const anchors = new Map();
  for (const block of blocks) {
    if (block.type === 'heading') {
      block.anchor = anchorFor(block.text, seen);
      anchors.set(block.anchor, bookmarkName(block.anchor));
    }
  }

  const runsFor = (text, base) => {
    const runs = [];
    for (const piece of inlinePieces(text)) {
      const style = {
        text: piece.text,
        bold: Boolean(piece.bold || (base && base.bold)),
        italics: Boolean(piece.italics || (base && base.italics)),
        size: (base && base.size) || 22,
        font: piece.code ? 'Courier New' : FONT,
        color: (base && base.color) || undefined,
      };
      if (piece.link && piece.link.startsWith('#') && anchors.has(piece.link.slice(1))) {
        runs.push(new InternalHyperlink({
          anchor: anchors.get(piece.link.slice(1)),
          children: [new TextRun({ ...style, color: '2D6A9F', underline: {} })],
        }));
      } else if (piece.link && /^(https?:|mailto:)/.test(piece.link)) {
        runs.push(new ExternalHyperlink({
          link: piece.link,
          children: [new TextRun({ ...style, color: '2D6A9F', underline: {} })],
        }));
      } else {
        runs.push(new TextRun(style));
      }
    }
    return runs;
  };

  const headingLevels = [HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3,
    HeadingLevel.HEADING_4, HeadingLevel.HEADING_5, HeadingLevel.HEADING_6];
  const headingSizes = [40, 32, 26, 23, 22, 22];
  const headingColors = ['0D0D0D', '1A1A1A', '2D6A9F', '333333', '333333', '333333'];

  const children = [];
  for (const block of blocks) {
    if (block.type === 'heading') {
      const level = block.level - 1;
      headingCount += 1;
      children.push(new Paragraph({
        heading: headingLevels[level],
        pageBreakBefore: headingCount > 1 && block.level === breakLevel,
        keepNext: true,
        spacing: { before: level === 0 ? 0 : 320, after: 140 },
        children: [new Bookmark({
          id: anchors.get(block.anchor),
          children: [new TextRun({
            text: stripInline(block.text), bold: true, italics: false, size: headingSizes[level], font: FONT, color: headingColors[level],
          })],
        })],
      }));
    } else if (block.type === 'image') {
      const file = path.isAbsolute(block.src) ? block.src : path.join(baseDir, decodeURI(block.src));
      if (!fs.existsSync(file)) {
        children.push(new Paragraph({ children: [new TextRun({ text: `[missing image: ${block.src}]`, italics: true, size: 20, font: FONT })] }));
        continue;
      }
      const data = fs.readFileSync(file);
      const size = jpegSize(data) || { width: 16, height: 9 };
      const width = Math.min(480, size.width);
      const height = Math.round(width * size.height / size.width);
      const type = /\.png$/i.test(file) ? 'png' : 'jpg';
      children.push(new Paragraph({
        keepNext: true,
        spacing: { before: 200, after: 60 },
        children: [new docx.ImageRun({
          type, data, transformation: { width, height },
          altText: { title: 'image', description: block.alt || 'image', name: 'image' },
        })],
      }));
    } else if (block.type === 'paragraph') {
      children.push(new Paragraph({ spacing: { after: 180 }, children: runsFor(block.text) }));
    } else if (block.type === 'quote') {
      children.push(new Paragraph({
        indent: { left: 567 },
        spacing: { after: 180 },
        children: runsFor(block.text, { italics: true }),
      }));
    } else if (block.type === 'rule') {
      children.push(new Paragraph({
        border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'BBBBBB', space: 1 } },
        spacing: { after: 180 },
        children: [],
      }));
    } else if (block.type === 'list') {
      for (const item of block.items) {
        if (item.number === null) {
          children.push(new Paragraph({
            bullet: { level: item.level },
            spacing: { after: 80 },
            children: runsFor(item.text),
          }));
        } else {
          children.push(new Paragraph({
            indent: { left: 567 + item.level * 425, hanging: 425 },
            spacing: { after: 80 },
            children: [new TextRun({ text: `${item.number}.\t`, size: 22, font: FONT }), ...runsFor(item.text)],
          }));
        }
      }
    } else if (block.type === 'code') {
      for (const line of block.lines.length ? block.lines : ['']) {
        children.push(new Paragraph({
          keepLines: true,
          keepNext: true,
          spacing: { before: 0, after: 0 },
          shading: { type: ShadingType.CLEAR, fill: 'F4F4F4', color: 'auto' },
          children: [new TextRun({ text: line.replace(/\t/g, '    ') || ' ', font: 'Courier New', size: 17 })],
        }));
      }
      children.push(new Paragraph({ spacing: { after: 180 }, children: [] }));
    } else if (block.type === 'table') {
      const columns = Math.max(block.header.length, ...block.rows.map((r) => r.length));
      const cell = (text, header) => new TableCell({
        width: { size: Math.floor(9360 / columns), type: WidthType.DXA },
        shading: header ? { type: ShadingType.CLEAR, fill: 'EDEDED', color: 'auto' } : undefined,
        margins: { top: 60, bottom: 60, left: 100, right: 100 },
        children: [new Paragraph({ children: runsFor(text || '', { size: 19, bold: header }) })],
      });
      const pad = (row) => row.concat(Array(Math.max(0, columns - row.length)).fill(''));
      children.push(new Table({
        width: { size: 9360, type: WidthType.DXA },
        rows: [
          new TableRow({ tableHeader: true, children: pad(block.header).map((t) => cell(t, true)) }),
          ...block.rows.map((row) => new TableRow({ children: pad(row).map((t) => cell(t, false)) })),
        ],
      }));
      children.push(new Paragraph({ spacing: { after: 180 }, children: [] }));
    }
  }
  return children;
}

module.exports = { buildMarkdownChildren, parseBlocks, inlinePieces, anchorFor };
