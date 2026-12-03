"""Actual browser QA of BR-02, using a loopback server; no external assets."""
import argparse
from collections import Counter
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
from urllib.parse import urlparse, unquote
from playwright.sync_api import sync_playwright, expect

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
REL = HERE.relative_to(EPISODE).as_posix()
WIDTHS = (360, 390, 768, 1280, 1440)
SAMPLES = ("S01E02", "S24E03", "S31E06")


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(EPISODE)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def expected():
    candidates = json.loads((HERE / "candidates.json").read_text())
    counts = Counter(str(c["category"]) for c in candidates)
    by_category = {k: sorted(c["episode"] for c in candidates if str(c["category"]) == k)
                   for k in ("1", "2", "3")}
    manifest = json.loads((HERE / "manifest.json").read_text())
    assert len(candidates) == manifest["population"]["selected_cards"]
    assert all(counts[k] == manifest["category_counts"][k] for k in by_category)
    return by_category


def run(chromium=None, output=None):
    output = Path(output or "/tmp/br02-qa")
    output.mkdir(parents=True, exist_ok=True)
    by_category = expected()
    results = []
    with serve() as origin, sync_playwright() as p:
        kwargs = {"executable_path": chromium} if chromium else {}
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"], **kwargs)
        version = browser.version
        for w in WIDTHS:
            context = browser.new_context(viewport={"width": w, "height": 900},
                                          has_touch=w <= 390, accept_downloads=True,
                                          reduced_motion="reduce")
            errors, external, failures = [], [], []
            def guard(route):
                if route.request.url.startswith(origin + "/"):
                    route.continue_()
                else:
                    external.append(route.request.url)
                    route.abort()
            context.route("**/*", guard)
            page = context.new_page()
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("response", lambda r: failures.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            url = f"{origin}/{REL}/index.html"
            page.goto(url)
            assert page.locator("article.card").count() == sum(map(len, by_category.values()))
            for k, ids in by_category.items():
                actual = page.locator(f"#cat{k} article").evaluate_all("(nodes) => nodes.map(n => n.id).sort()")
                assert actual == ids, f"category {k} differs from candidates"
            sizes = page.evaluate("({scroll:document.documentElement.scrollWidth,viewport:window.innerWidth})")
            assert sizes["scroll"] <= sizes["viewport"], f"horizontal overflow {w}: {sizes}"
            expect(page.get_by_role("heading", name="Resumen ejecutivo")).to_be_visible()
            local_links = page.locator("a[href]").evaluate_all("(a) => a.map(x=>x.href)")
            for link in set(local_links):
                if not link.startswith(origin + "/"):
                    continue
                parsed = urlparse(link)
                target = EPISODE / unquote(parsed.path).lstrip("/")
                assert target.is_file(), f"missing local link {target}"
                if target == HERE / "index.html" and parsed.fragment:
                    assert page.locator(f"[id='{parsed.fragment}']").count() == 1
            # Keyboard navigation and accordion interaction.
            nav = page.locator('nav a[href="#followup"]')
            nav.focus()
            page.keyboard.press("Enter")
            expect(page).to_have_url(url + "#followup")
            summary = page.locator("#S01E02 summary")
            summary.focus()
            page.keyboard.press("Enter")
            expect(page.locator("#S01E02 details")).not_to_have_attribute("open", "")
            page.keyboard.press("Enter")
            expect(page.locator("#S01E02 details")).to_have_attribute("open", "")
            # Touch on mobile, click on desktop, including the reclassified card.
            creek = page.locator("#S31E06 summary")
            toggle = creek.tap if w <= 390 else creek.click
            toggle()
            assert page.locator("#S31E06 details").get_attribute("open") is None
            toggle()
            assert page.locator("#S31E06 details").get_attribute("open") is not None
            # Actual export, not merely existence of a link.
            for file in ("coverage.csv", "candidates.json"):
                with page.expect_download() as pending:
                    page.locator(f'a[href="{file}"]').click()
                download = pending.value
                assert download.suggested_filename == file
                assert download.path().read_bytes() == (HERE / file).read_bytes()
            if w in (360, 1280):
                page.goto(url)
                page.evaluate("window.scrollTo(0,0)")
                page.screenshot(path=str(output / f"br02-{w}-top.png"))
                page.locator("#S31E06").scroll_into_view_if_needed()
                page.screenshot(path=str(output / f"br02-{w}-clear-creek.png"))
            # Verify navigation into the existing atlas and re-entry to this module.
            for ident in SAMPLES:
                page.goto(url)
                link = page.locator(f"#{ident} a[href*='observation=']")
                assert link.get_attribute("href").endswith(ident)
                link.click()
                expect(page.locator("#inspect")).to_contain_text(ident)
                page.reload()
                expect(page.locator("#inspect")).to_contain_text(ident)
                page.go_back()
                expect(page.locator("#" + ident)).to_be_visible()
            assert not errors and not external and not failures, (errors, external, failures)
            results.append({"width": w, "cards": sum(map(len, by_category.values())),
                            "category_counts": {k: len(v) for k, v in by_category.items()},
                            "no_horizontal_overflow": True, "scroll_width": sizes["scroll"],
                            "keyboard_navigation_and_toggle": True, "toggle": "tap" if w <= 390 else "click",
                            "exact_downloads": ["coverage.csv", "candidates.json"],
                            "local_links_verified": True, "atlas_ids_reload_return": list(SAMPLES),
                            "external_requests": external, "page_errors": errors,
                            "http_errors": failures})
            context.close()
        browser.close()
    return {"browser": version, "scope": "BR-02 render plus atlas link/selection roundtrip, not entire atlas QA",
            "results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--chromium", default=None, help="Optional executable; default Playwright managed browser")
    parser.add_argument("--output", default="/tmp/br02-qa")
    args = parser.parse_args()
    report = run(args.chromium, args.output)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    (Path(args.output) / "browser.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
