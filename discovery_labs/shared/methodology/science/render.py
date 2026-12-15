"""Optional QA. Run python render.py in science/ with Playwright and Chromium."""
from pathlib import Path
import subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright

with tempfile.TemporaryDirectory() as folder, sync_playwright() as pw:
    html = Path(folder) / "preview.html"
    html.write_bytes(subprocess.check_output(["node", "index.cjs", "--html"]))
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in [360, 1280]:
        page = browser.new_page(viewport=dict(width=width, height=840))
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(html.as_uri())
        assert not errors, errors
        assert page.locator("#counts svg").count()
        assert page.locator("main > svg circle").count() == 12
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("summary").click()
        assert page.get_by_text("5 y 6.").is_visible()
        out = Path(tempfile.mkdtemp()) / f"paired-{width}.png"
        page.screenshot(path=out, full_page=True)
        print(width, browser.version, out)
        page.close()
    browser.close()
