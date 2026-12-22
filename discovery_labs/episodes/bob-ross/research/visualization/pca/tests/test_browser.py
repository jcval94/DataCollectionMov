"""Optional real browser QA using Playwright and locally installed Chromium."""
import json
import os
from pathlib import Path
import tempfile
import unittest
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build
from fixture import fixture
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright=None

@unittest.skipUnless(sync_playwright,"Playwright required")
class Browser(unittest.TestCase):
    def test_offline_and_responsive(self):
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
            override=os.environ.get("PCA_CHROMIUM")
            system=Path("/usr/lib/chromium/chromium").exists()
            if not (override or system or Path(p.chromium.executable_path).exists()):
                self.skipTest("Chromium unavailable")
            opts={"args":["--no-sandbox"]}
            if override or system: opts["executable_path"]=override or "/usr/bin/chromium"
            browser=p.chromium.launch(**opts)
            url=Path(tmp)/"fixture.html";url.write_text(build.render(build.validate_bundle(fixture(),fixture=True)))
            ctx=browser.new_context(offline=True,accept_downloads=True);page=ctx.new_page();errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
            for size in (360,390,768,1280,1440):
                page.set_viewport_size({"width":size,"height":900}); page.goto((build.MODULE/"index.html").as_uri())
                self.assertEqual(page.locator(".pending").count(),6);self.assertEqual(page.locator("svg").count(),0)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.goto(url.as_uri()); self.assertEqual(page.locator("#scores svg circle").count(),12)
                self.assertEqual(page.locator("#adversary svg circle").count(),12);self.assertEqual(page.locator("#extremes button").count(),9)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                page.locator("#scores circle").first.focus();self.assertIn("FIX-01",page.locator("#inspector").inner_text())
                page.select_option("#pc","PC2");self.assertEqual(page.locator("#weights .neg").count(),1)
                page.select_option("#variant","standardized");page.click("#reset")
                self.assertEqual(page.locator("#variant").input_value(),"centered")
            with page.expect_download() as d: page.click("#download")
            self.assertEqual(json.loads(d.value.path().read_text())["status"],"TEST_FIXTURE")
            self.assertEqual(errors,[]);browser.close()

class ReviewBrowser(unittest.TestCase):
    @unittest.skipUnless(sync_playwright,"Playwright required")
    def test_review_preview(self):
        import importlib.util
        if not (importlib.util.find_spec("numpy") and importlib.util.find_spec("scipy")):
            self.skipTest("Scientific dependencies required")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
            override=os.environ.get("PCA_CHROMIUM")
            system=Path("/usr/lib/chromium/chromium").exists()
            if not (override or system or Path(p.chromium.executable_path).exists()):
                self.skipTest("Chromium unavailable")
            from review import assemble
            opts={"args":["--no-sandbox"]}
            if override or system: opts["executable_path"]=override or "/usr/bin/chromium"
            browser=p.chromium.launch(**opts)
            file=Path(tmp)/"review.html";file.write_text(build.render(assemble(),preview=True))
            ctx=browser.new_context(offline=True);page=ctx.new_page();errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
            for width in (360,1280):
                page.set_viewport_size({"width":width,"height":900});page.goto(file.as_uri())
                self.assertIn("SIN APROBACIÓN",page.locator("#status").inner_text())
                self.assertEqual(page.locator("#variant option").count(),16)
                self.assertEqual(page.locator("#journey circle").count(),381)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"Overflow at {width}")
                page.locator("#angle").evaluate("(el)=>{el.value=90;el.dispatchEvent(new Event('input'))}")
                self.assertIn("PC2 × 1",page.locator("#direction-meta").inner_text())
                page.locator("#journey circle").first.focus()
                self.assertIn("score proyectado",page.locator("#journey-inspector").inner_text())
                page.select_option("#variant","reduced_without_frame_centrado_378")
                self.assertEqual(page.locator("#journey circle").count(),378)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"),f"Overflow at {width}, reduced")
                page.click("#reset")
                self.assertEqual(page.locator("#variant").input_value(),"familias_estandarizado_381")
            self.assertEqual(errors,[]);browser.close()
