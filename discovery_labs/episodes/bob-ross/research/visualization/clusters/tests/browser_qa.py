"""Optional actual-browser acceptance; local Chromium required."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

HERE = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--chromium", required=True)
    p.add_argument("--screenshots", type=Path)
    args = p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,headless=True,args=["--no-sandbox"])
        for width in (360,1280):
            page=browser.new_page(viewport={"width":width,"height":900},accept_downloads=True)
            errors=[]; net=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            page.on("request",lambda r: net.append(r.url) if r.url.startswith(("http:","https:")) else None)
            page.goto((HERE/"index.html").as_uri())
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),width
            expect(page.locator("svg[role=group]")).to_have_count(2)
            sizes=page.locator("#ross-clusters-o1-group-sizes")
            for k in (2,3,4,5,6):
                sizes.get_by_role("combobox").select_option(f"k{k}")
                expect(sizes.locator("[data-mark-id]")).to_have_count(k)
                sizes.locator("[data-mark-id]").first.focus()
                sizes.locator("[data-mark-id]").first.press("Enter")
                expect(sizes.locator("[data-mark-id]").first).to_have_attribute("aria-pressed","true")
                with page.expect_download() as dl:
                    sizes.get_by_role("button",name="Exportar JSON").click()
                data=json.loads(Path(dl.value.path()).read_text())
                assert data["context"]["n"]==381 and sum(r["value"] for r in data["rows"])==381
            with page.expect_download() as dl:
                sizes.get_by_role("button",name="Exportar CSV").click()
            assert dl.value.suggested_filename.endswith(".csv")
            expect(page.get_by_role("link",name="S09E10",exact=True).first).to_have_attribute("href","../atlas/index.html#observation=S09E10")
            assert not errors and not net,(errors,net)
            if args.screenshots:
                args.screenshots.mkdir(parents=True,exist_ok=True)
                page.screenshot(path=str(args.screenshots/f"clusters-{width}.png"),full_page=True)
            page.close()
            fallback=browser.new_page(viewport={"width":width,"height":900},java_script_enabled=False)
            fallback.goto((HERE/"index.html").as_uri())
            expect(fallback.locator("[data-adl-fallback]").first).to_be_visible()
            fallback.close()
        browser.close()
    print("PASS actual browser 360/1280, filters, keyboard, downloads, fallback")
if __name__=="__main__":
    main()
