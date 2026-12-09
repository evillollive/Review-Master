# Manual script workflow

Run the pipeline scripts yourself, without an AI agent. Back to the [README](../README.md).

You can also run the runtime directly:

```bash
python3 scripts/process.py \
  --source "/path/or/video-url" \
  --out-dir /tmp/review-master-demo
```

The command writes `manifest_lite.json`, `manifest.json`, contact sheets, selected-frame candidates, transcript files when available, and a pipeline report. Then generate frame picks:

```bash
python3 scripts/select_frames.py /tmp/review-master-demo/manifest_lite.json 10
```

Before building a Word document, validate the spec and lint its quality:

```bash
python3 scripts/validate_spec_paths.py /tmp/review-master-demo/spec.json
python3 scripts/lint_spec_quality.py /tmp/review-master-demo/spec.json
node scripts/build-docx.js --spec /tmp/review-master-demo/spec.json
```

For guarded end-to-end runs, see:

```bash
python3 scripts/run_guarded_pipeline.py --help
```

