"""Actual local browser checks. Requires Playwright and working Chromium."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE=Path(__file__).resolve().parent

def run(chromium):
    results=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=chromium,headless=True,args=["--no-sandbox"])
        for w in [360,390,768,1280,1440]:
            page=browser.new_page(viewport={"width":w,"height":900},is_mobile=False)
            errors=[]
            remote=[]
            page.on("pageerror",lambda e: errors.append(str(e)))
            page.on("request",lambda r: remote.append(r.url) if r.url.startswith(("http:","https:")) else None)
            page.goto((HERE/"index.html").as_uri())
            assert page.locator("article.card").count()==23
            assert page.locator("#cat1 article").count()==8
            assert page.locator("#cat2 article").count()==11
            assert page.locator("#cat3 article").count()==4
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"horizontal overflow {w}"
            assert page.get_by_role("heading",name="Resumen ejecutivo").is_visible()
            summary=page.locator("#S01E02 summary")
            summary.focus()
            page.keyboard.press("Enter")
            assert page.locator("#S01E02 details").get_attribute("open") is None
            page.keyboard.press("Enter")
            assert page.locator("#S01E02 details").get_attribute("open") is not None
            page.locator("#S01E02 summary").click()
            assert page.locator("#S01E02 details").get_attribute("open") is None
            page.locator("#S01E02 summary").click()
            assert not errors and not remote
            assert page.locator("#S01E02 a[href*='observation=']").get_attribute("href").endswith("S01E02")
            results.append({"width":w,"cards":23,"no_horizontal_overflow":True,"keyboard_toggle":True,"click_toggle":True,"no_external_requests":True,"page_errors":errors})
            if w in (360,1280):
                page.evaluate("window.scrollTo(0,0)")
                page.screenshot(path=f"/tmp/br02-{w}.png")
            page.close()
        browser.close()
    return results

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--chromium",default="/usr/bin/chromium")
    args=parser.parse_args()
    print(json.dumps(run(args.chromium),ensure_ascii=False,indent=2))
