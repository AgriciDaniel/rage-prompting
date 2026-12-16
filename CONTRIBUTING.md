# Bring your worst take

A strong test starts with a fictional rant that changes direction. Give us the first interpretation, the correction and the single thing that must survive.

## Local checks

Run these from the repository root using Python 3.11+ and Node 20+. The demo itself needs only a browser.

```sh
python3 tests/check.py
python3 tests/distribution.py
npm ci --ignore-scripts
CHROMIUM_PATH=/path/to/chrome npm test
cd brain
python3 tests/test_pipeline.py
python3 scripts/audit_brain.py --json --report-only
```

The pipeline regenerates the disposable sample vault in `brain/examples/sample-vault/` and builds test packages in `brain/dist/`. Never keep personal work there. With Brainstein installed, run `brainstein eval brain --json` from the project root. These checks measure structure and behavior on fixtures. They cannot grade a joke or predict audience reaction.

## Keep the copies in sync

Edit the [canonical notes](brain/assets/template-brain/wiki/deliverables/), [skill](rage-prompting/SKILL.md) or [voice directions](rage-prompting/references/booth.md). Run `python3 tools/sync.py` to regenerate the portable notes and browser context. Review the diff for private information and answer keys. The [trial report](brain/assets/template-brain/wiki/experiments/Translation%20Trial.md) explains the limits of the evaluation.

## Privacy

Keep working vaults outside this checkout. Never add raw sources, recordings, transcripts, environment files, credentials or personal logs. Use a clean copy for review. See [Security](SECURITY.md).

Please follow our [code of conduct](CODE_OF_CONDUCT.md). For a software bug, use the bug report template. For a lost detail in a translation, choose **Break the translator**.
