"""Optional actual Chromium QA. Requires locally provisioned Playwright/Chromium.
Run: python tests/test_browser.py (or CHROMIUM_EXECUTABLE=/path/to/chromium ...).
Not silently skipped; failure means browser QA is pending.
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import tempfile
import csv

PAGE = (Path(__file__).resolve().parents[1]/"index.html").as_uri()

with sync_playwright() as p:
    options={"args":["--no-sandbox"]}
    if os.environ.get("CHROMIUM_EXECUTABLE"): options["executable_path"]=os.environ["CHROMIUM_EXECUTABLE"]
    b=p.chromium.launch(**options)
    for w in [360,390,768,1280,1440]:
        page=b.new_page(viewport={"width":w,"height":900},has_touch=w<=390,is_mobile=w<=390,accept_downloads=True)
        errors=[]; page.on("pageerror",lambda err: errors.append(str(err)))
        page.context.set_offline(True)
        page.goto(PAGE)
        expect(page.locator("#heatmap button[data-pair]")).to_have_count(66)
        expect(page.locator("#episode-list button")).to_have_count(20)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),f"overflow {w}"
        page.locator("#direction").select_option("zero")
        expect(page.locator("#heatmap button[data-pair]")).to_have_count(5)
        page.locator("#min-obs").fill("1")
        expect(page.locator("#empty-pairs")).to_be_visible()
        page.locator("#reset").click()
        cell=page.locator("#heatmap button[data-pair='lagos--mar']")
        if w<=390:cell.tap()
        else:cell.press("Enter")
        expect(page.locator("#pair-title")).to_contain_text("Lagos · Mar")
        expect(page.locator("#episode-list button")).to_have_count(0)
        page.locator("[data-cont-a='1'][data-cont-b='0']").click()
        expect(page.locator("#episode-list button")).to_have_count(131)
        page.locator("#clear-combo").click()
        page.locator("#episode-search").fill("S09E10")
        expect(page.locator("#episode-list button")).to_have_count(1)
        page.locator("#episode-list button").click()
        expect(page.locator("#episode-card")).to_contain_text("no es una pintura vacía")
        page.locator("#cw-open").click()
        expect(page.locator("#episode-list button")).to_have_count(28)
        with page.expect_download() as info: page.locator("#download-episodes").click()
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"episodes.csv";info.value.save_as(out)
            with out.open() as fh:assert len(list(csv.DictReader(fh)))==28
        assert not errors,errors
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),f"detail overflow {w}"
        page.close()
        print(f"PASS browser {w}px")
    b.close()
