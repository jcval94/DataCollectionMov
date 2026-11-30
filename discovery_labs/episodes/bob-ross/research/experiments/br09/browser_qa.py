#!/usr/bin/env python3
"""Offline QA for this draft page only; never opens/publishes other modules."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent


def check(chromium, screenshots=None):
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chromium, headless=True, args=["--no-sandbox"])
        for width in (360, 1280):
            context = browser.new_context(viewport={"width": width, "height": 900}, offline=True,
                                          is_mobile=width == 360, has_touch=width == 360)
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto((HERE / "index.html").as_uri(), wait_until="load")
            page.get_by_role("heading", name="Resumen ejecutivo").wait_for()
            assert page.get_by_role("heading", name="Resumen ejecutivo").is_visible()
            assert page.get_by_role("img", name="Tamaños exactos de los dos grupos archivados").is_visible()
            chart = page.locator("#ross-br09-audit-tiny-cluster")
            assert chart.locator("rect").count() == 3
            lengths = [float(x) for x in chart.locator("rect").evaluate_all("(els) => els.map(e => e.getAttribute('width'))")]
            assert abs(sum(lengths[1:]) - lengths[0]) < 1e-6
            assert chart.bounding_box()["width"] > 200
            assert page.locator("tbody tr").count() == 5
            assert page.get_by_role("link", name="Inspeccionar episodios en el atlas único →").get_attribute("href") == "../../visualization/atlas/index.html"
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
            assert not errors, errors
            page.keyboard.press("Tab")
            assert page.evaluate("document.activeElement.tagName") == "A"
            assert page.evaluate("getComputedStyle(document.activeElement).outlineStyle") != "none"
            if screenshots:
                page.screenshot(path=str(Path(screenshots)/f"br09-{width}.png"), full_page=True)
            results.append({"width":width, "offline":True, "overflow":False, "chart_marks_verified":True,
                            "table_verified":True, "links_present":True, "keyboard_focus":True,
                            "page_errors":len(errors)})
            context.close()
        browser.close()
    return results


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--chromium", required=True)
    p.add_argument("--screenshots")
    args = p.parse_args()
    print(json.dumps(check(args.chromium, args.screenshots), indent=2))
