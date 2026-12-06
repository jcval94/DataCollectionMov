"""Optional browser QA: Python Playwright with installed Chromium. Fails honestly if unavailable."""
from pathlib import Path
from playwright.sync_api import sync_playwright
URL=(Path(__file__).resolve().parents[1]/"index.html").as_uri()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (360,390,768,1280,1440):
        page=b.new_page(viewport={"width":w,"height":900});errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(URL);assert page.locator("svg").count()==3
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        for el in page.locator("svg").all():assert el.bounding_box()["height"]>100
        s=page.locator("summary").first;s.focus();page.keyboard.press("Enter");assert page.locator("details").first.get_attribute("open") is not None
        assert (page.locator('a[href*="observation=S07E06"]').first.get_attribute("href")).endswith("S07E06")
        assert not errors;page.close()
    b.close()
