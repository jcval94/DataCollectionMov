"""Actual browser acceptance, intentionally separate from DOM/light QA."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from test_integration import PAGES, configs, HERE

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--chromium", required=True)
    ap.add_argument("--screenshots", type=Path)
    args=ap.parse_args()
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=args.chromium,headless=True,args=["--no-sandbox"])
        for width in (360,1280):
            for target in PAGES:
                page=browser.new_page(viewport={"width":width,"height":850},accept_downloads=True)
                errors=[];net=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                page.on("request",lambda r:net.append(r.url) if r.url.startswith(("http:","https:")) else None)
                page.goto(target.as_uri())
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),target
                for config in configs(target):
                    f=page.locator("#"+config["chart"]["chart_id"])
                    expect(f.locator("svg[role=group]")).to_have_count(1)
                    expect(f.locator("[data-adl-fallback]")).to_be_hidden()
                    mark=f.locator("[data-mark-id]").first
                    mark.scroll_into_view_if_needed()
                    page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
                    f.locator(".adl-chartbox").focus();page.keyboard.press("Tab");expect(mark).to_be_focused()
                    mark.press("Enter");expect(mark).to_have_attribute("aria-pressed","true")
                    if len(config["views"])>1:f.get_by_role("combobox").select_option(config["views"][1]["id"])
                    with page.expect_download() as download:f.get_by_role("button",name="Exportar JSON").click()
                    data=json.loads(Path(download.value.path()).read_text())
                    assert data["chart"]["dataset_hash"]==config["chart"]["dataset_hash"]
                    with page.expect_download() as download:f.get_by_role("button",name="Exportar CSV").click()
                    assert download.value.suggested_filename.endswith(".csv")
                assert not errors and not net,(errors,net)
                if args.screenshots:
                    args.screenshots.mkdir(parents=True,exist_ok=True)
                    page.screenshot(path=str(args.screenshots/f"{target.parent.parent.name}-{target.parent.name}-{target.stem}-{width}.png"))
                page.close()
                static=browser.new_page(viewport={"width":width,"height":850},java_script_enabled=False)
                static.goto(target.as_uri())
                for config in configs(target):expect(static.locator("#"+config["chart"]["chart_id"]+" [data-adl-fallback]")).to_be_visible()
                static.close()
        browser.close()
    print("PASS real browser, 2 viewports, 5 documents, no-JS fallback, keyboard and downloads")
if __name__=="__main__":main()
