"""Validate private reader candidate offline, using exact repository documents.

Fixture is source of existing reader UI (v5) with current tabs. No publication.
The two previously available experimental tabs remain unchanged; files retained in
existing private reader, not imported to this branch or tested as new science.
"""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect
from static_qa import E, HERE
import shutil

def main():
    a=argparse.ArgumentParser()
    a.add_argument("--chromium",required=True);a.add_argument("--out",type=Path,required=True)
    args=a.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as d, sync_playwright() as p:
        root=Path(d)
        shutil.copyfile(HERE/"reader_candidate.html",root/"index.html")
        (root/"informes").symlink_to(E,target_is_directory=True)
        browser=p.chromium.launch(executable_path=args.chromium,headless=True,args=["--no-sandbox"])
        for width in (360,1280):
            context=browser.new_context(viewport={"width":width,"height":900},has_touch=width==360,accept_downloads=True)
            page=context.new_page();errors=[];net=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.on("request",lambda r:net.append(r.url) if r.url.startswith(("http:","https:")) else None)
            context.route("http**",lambda x:x.abort())
            page.goto((root/"index.html").as_uri())
            tabs=page.get_by_role("tab");frame=page.frame_locator("#documento")
            expect(tabs.nth(3)).to_have_attribute("aria-selected","true")
            expect(frame.locator("h1").first).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert page.locator("#documento").bounding_box()["height"]>500
            page.screenshot(path=str(args.out/f"reader-guide-{width}.png"))
            tabs.nth(3).focus();page.keyboard.press("ArrowLeft")
            expect(tabs.nth(2)).to_have_attribute("aria-selected","true")
            expect(tabs.nth(2)).to_be_focused()
            expect(frame.get_by_text("HF-02 v03",exact=False).first).to_be_visible()
            assert frame.locator("html").evaluate("e=>e.scrollWidth<=e.ownerDocument.defaultView.innerWidth")
            fig=frame.locator("#hf02-v03-k4")
            expect(fig.locator("svg[role=group]")).to_have_count(1)
            with page.expect_download() as dl:fig.get_by_role("button",name="Exportar JSON").click()
            assert dl.value.suggested_filename.endswith(".json")
            page.screenshot(path=str(args.out/f"reader-hf02-v03-{width}.png"))
            t=tabs.nth(7);t.tap() if width==360 else t.click()
            expect(t).to_have_attribute("aria-selected","true")
            expect(frame.locator("h1")).to_have_text("Tres ceros, seis perfiles: ¿qué estamos midiendo?")
            assert frame.locator("html").evaluate("e=>e.scrollWidth<=e.ownerDocument.defaultView.innerWidth")
            page.screenshot(path=str(args.out/f"reader-audit-{width}.png"))
            page.reload();expect(tabs.nth(7)).to_have_attribute("aria-selected","true")
            expect(frame.locator("#BR09-annotation-profiles")).to_be_visible()
            assert not errors and not net,(errors,net)
            context.close()
        browser.close()
    print("PASS reader candidate 360/1280, default context, keyboard and touch, iframe downloads, reload, no external resources")

if __name__=="__main__": main()
