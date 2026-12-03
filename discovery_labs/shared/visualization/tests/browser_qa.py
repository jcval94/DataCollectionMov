#!/usr/bin/env python3
"""Offline Chromium interaction/viewport checks (optional QA dependency Playwright)."""
import argparse
import re
import csv
import io
import json
import shutil
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

HERE = Path(__file__).resolve().parents[1]


def csv_download(page, section):
    with page.expect_download() as event:
        section.get_by_role("button", name="Exportar CSV").click()
    download = event.value
    with open(download.path(), encoding="utf-8", newline="") as handle:
        data = handle.read()
    assert download.suggested_filename.endswith(".csv")
    return list(csv.DictReader(io.StringIO(data)))


def json_download(page, section):
    with page.expect_download() as event:
        section.get_by_role("button", name="Exportar JSON").click()
    download = event.value
    assert download.suggested_filename.endswith(".json")
    return json.loads(Path(download.path()).read_text(encoding="utf-8"))


def check(page, domain, width, screenshots):
    errors, network = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: network.append(r.url) if r.url.startswith(("http:", "https:")) else None)
    page.goto((HERE / "fixtures" / domain / "index.html").as_uri())
    expect(page.get_by_text("FIXTURE SINTÉTICO", exact=False).first).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Page-level overflow"
    sections = page.locator("main > section")
    expect(sections).to_have_count(3 if domain == "commerce" else 2)
    for section in sections.all():
        expect(section.locator("svg[role=group] desc")).to_have_count(1)
        expect(section.locator(".adl-context")).to_contain_text("Denominador")
        expect(section.locator(".adl-context")).to_contain_text("Incertidumbre")
        section.get_by_text("Evidencia y procedencia").click()
        expect(section.locator(".adl-provenance")).to_contain_text("data.json")
        expect(section.locator(".adl-provenance")).to_contain_text("DATA_ONLY")
        section.get_by_text("Evidencia y procedencia").click()
    if screenshots:
        screenshots.mkdir(parents=True, exist_ok=True)
        for section in sections.all():
            section.screenshot(path=str(screenshots / f"{domain}-{width}-{section.get_attribute('id')}.png"))
    if domain == "commerce":
        trend = page.locator("#commerce-trend")
        expect(trend.locator("polyline")).to_have_count(2)
        expect(trend.locator(".adl-context")).to_contain_text("24 transacciones")
        expect(trend.locator(".adl-status")).to_contain_text("n = 24")
        ticks = trend.locator(".adl-tick").all_text_contents()
        first_mark = trend.locator('[data-mark-id="t1"]')
        first_mark.focus()
        expect(first_mark).to_be_focused()
        first_mark.press("Enter")
        expect(trend.locator(".adl-inspector")).to_contain_text("-2")
        expect(first_mark).to_have_attribute("aria-pressed", "true")
        if width == 1280:
            trend.locator('[data-mark-id="t4"]').hover()
            expect(trend.locator(".adl-inspector")).to_contain_text("3")
        first_mark.press("Tab")
        expect(trend.locator('[data-mark-id="t2"]')).to_be_focused()
        expect(trend.locator(".adl-inspector")).to_contain_text("Cero explícito")
        trend.get_by_role("combobox").select_option("channel-a")
        expect(trend.locator(".adl-context")).to_contain_text("8 transacciones")
        expect(trend.locator(".adl-status")).to_contain_text("n = 8")
        assert trend.locator(".adl-tick").all_text_contents() == ticks
        expect(trend.locator(".adl-inspector")).to_contain_text("Selecciona")
        rows = csv_download(page, trend)
        assert rows[0]["delta"] == "-1" and rows[1]["delta"] == "0" and rows[2]["delta"] == ""
        data = json_download(page, trend)
        assert data["context"]["n"] == 8 and data["rows"][2]["delta"] is None
        assert data["chart"]["dataset_hash"]
        trend.get_by_text("Datos exactos de la vista").click()
        trend.get_by_role("button", name="Inspeccionar t3").click()
        expect(trend.locator(".adl-inspector")).to_contain_text("Sin dato")
        trend.get_by_role("combobox").select_option("empty")
        expect(trend.locator(".adl-empty")).to_contain_text("Sin datos")
        expect(trend.get_by_role("button", name="Exportar CSV")).to_be_disabled()
        expect(trend.locator(".adl-status")).to_contain_text("n = 0")
        trend.get_by_role("button", name="Restablecer").click()
        expect(trend.locator(".adl-status")).to_contain_text("n = 24")
        bar = page.locator("#commerce-categories")
        expect(bar.locator('[data-mark-id="b1"] .adl-negative')).to_have_count(1)
        expect(bar.locator('[data-mark-id="b2"] circle')).to_have_count(1)
        expect(bar.locator('[data-mark-id="b4"]')).to_contain_text("Sin dato")
        intervals = page.locator("#commerce-interval")
        expect(intervals.locator('[data-mark-id="i1"] .adl-interval')).to_have_count(3)
        expect(intervals.locator('[data-mark-id="i3"] .adl-interval')).to_have_count(0)
    else:
        heat = page.locator("#mobility-od")
        expect(heat.locator(".adl-context")).to_contain_text("60 viajes")
        expect(heat.locator('[data-mark-id="m1"]')).to_contain_text("0")
        expect(heat.locator('[data-mark-id="m4"]')).to_contain_text("—")
        color = heat.locator('[data-mark-id="m1"] rect').first.get_attribute("fill")
        assert color != heat.locator('[data-mark-id="m4"] rect').first.get_attribute("fill")
        mark = heat.locator('[data-mark-id="m1"]')
        if width == 360:
            mark.tap()
        else:
            mark.click()
        expect(heat.locator(".adl-inspector")).to_contain_text("Cero explícito")
        expect(mark).to_have_attribute("aria-pressed", "true")
        heat.get_by_role("combobox").select_option("morning")
        expect(heat.locator(".adl-context")).to_contain_text("20 viajes")
        expect(heat.locator(".adl-status")).to_contain_text("n = 20")
        assert heat.locator('[data-mark-id="m1"] rect').first.get_attribute("fill") == color
        rows = csv_download(page, heat)
        assert rows[0]["lift"] == "0" and rows[3]["lift"] == ""
        assert "private_test_marker" not in rows[0]
        data = json_download(page, heat)
        assert data["context"]["n"] == 20 and data["rows"][0]["lift"] == 0
        assert "private_test_marker" not in data["rows"][0]
        assert "NOT_FOR_BROWSER_OR_EXPORT" not in page.content()
        scatter = page.locator("#mobility-scatter")
        expect(scatter.locator("[data-mark-id]")).to_have_count(3)
        scatter.get_by_text("Datos exactos de la vista").click()
        scatter.get_by_role("button", name="Inspeccionar s4").click()
        expect(scatter.locator(".adl-inspector")).to_contain_text("Sin dato")
    assert page.evaluate("""() => {
      const target=document.createElement('div');document.querySelector('main').append(target);
      const result=ADLVisual.mountSafe(target,{});
      const ok=!result.ok && !!target.querySelector('[role=alert]') && !target.querySelector('svg');
      target.remove();return ok;
    }""")
    assert not errors, errors
    assert not network, network
    print(f"PASS {domain} {width}px: layout, provenance, marks, views, inspector, CSV, fail closed, offline")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", default=shutil.which("chromium") or shutil.which("chromium-browser"))
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    with sync_playwright() as pw:
        kwargs = {"executable_path": args.chromium} if args.chromium else {}
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"], **kwargs)
        print("Chromium", browser.version)
        for width in (360, 1280):
            for domain in ("commerce", "mobility"):
                ctx = browser.new_context(viewport={"width": width, "height": 900}, device_scale_factor=1,
                                          has_touch=(width == 360), is_mobile=(width == 360),
                                          accept_downloads=True, offline=True)
                try:
                    check(ctx.new_page(), domain, width, args.screenshots)
                finally:
                    ctx.close()
        ctx = browser.new_context(java_script_enabled=False, offline=True)
        try:
            page = ctx.new_page()
            page.goto((HERE / "fixtures" / "commerce" / "index.html").as_uri())
            expect(page.locator("noscript table")).to_have_count(3)
            missing = page.locator("noscript td").filter(has_text=re.compile(r"^Sin dato$")).first
            expect(missing).to_be_visible()
        finally:
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
