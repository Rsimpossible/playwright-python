import pytest
from pathlib import Path

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == 'call' and rep.failed:
        try:
            page = item.funcargs.get('page')
            if page:
                out_dir = Path('playwright-report') / 'screenshots'
                out_dir.mkdir(parents=True, exist_ok=True)
                filename = f"{item.name}.png"
                path = out_dir / filename
                page.screenshot(path=str(path))
                print(f"Saved screenshot: {path}")
        except Exception as e:
            print(f"Failed to capture screenshot: {e}")
