# Google Playwright Automation (Python)

## Setup
python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
python -m playwright install

## Run tests
pytest

## After tests
python tools/inject_xray_keys.py

The JUnit results are at `playwright-report/results.xml`. Screenshots of failures are saved under `playwright-report/screenshots/`.
