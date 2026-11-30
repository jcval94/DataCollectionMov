"""Real Chromium browser QA, offline. Run with Python playwright and Chromium installed.

No installation performed by this module; no network assets. Screenshots optional.
"""
import argparse
import csv
import json
import shutil
import tempfile
from pathlib import Path
from xml.etree import ElementTree
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT/"data/atlas.json").read_text())
URL = (ROOT/"index.html").as_uri()
CHROMIUM = shutil.which("chromium") or shutil.which("google-chrome")
parser=argparse.ArgumentParser()
parser.add_argument("--screenshots",type=Path)
args=parser.parse_args()

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=CHROMIUM,headless=True,args=["--no-sandbox"])
    for width in (360,390,768,1280,1440):
        context=browser.new_context(viewport={"width":width,"height":900},offline=True,has_touch=width<768,accept_downloads=True)
        page=context.new_page()
        errors=[]; requests=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.on("request",lambda req:requests.append(req.url) if req.url.startswith(("http:","https:")) else None)
        page.goto(URL+"#observation=S14E08")
        assert page.locator(".cell").count()==403
        assert page.locator("#count").inner_text()=="403 / 403"
        assert page.locator(".episode-id").inner_text()=="S14E08"
        assert page.locator(".cell[aria-pressed=true]").get_attribute("data-id")=="S14E08"
        dimensions = page.evaluate("""() => ({
            viewport: innerWidth, document: document.documentElement.scrollWidth,
            regions: [...document.querySelectorAll('.scroll-grid,.table-scroll')].filter(e=>e.clientWidth>0)
              .map(e=>({client:e.clientWidth,scroll:e.scrollWidth,right:e.getBoundingClientRect().right}))
        })""")
        if dimensions["document"] > width:
            # Diagnose the source instead of clipping document overflow. Temporary
            # mutations are diagnostic only: initial assertion will still fail.
            diagnostic = page.evaluate("""() => {
              const candidates=[...document.querySelectorAll('body > *, main > *, section > *, .workspace > *, .panel > *, details > *, .scroll-grid,.table-scroll, .sr-only')].filter(e=>!['SCRIPT','STYLE'].includes(e.tagName));
              return candidates.map(e=>{
                const before=e.getAttribute('style'); e.style.setProperty('display','none','important');
                const sw=document.documentElement.scrollWidth;
                if(before===null)e.removeAttribute('style');else e.setAttribute('style',before);
                return {element:e.tagName+'#'+e.id+'.'+e.className,width:sw,rect:e.getBoundingClientRect().toJSON()};
              }).filter(x=>x.width<document.documentElement.scrollWidth);
            }""")
            print("overflow diagnostics:",diagnostic,flush=True)
        assert dimensions["document"] <= dimensions["viewport"], dimensions
        assert page.locator("#source").evaluate("""e=>e.scrollWidth<=e.clientWidth+1"""), "provenance URL overflow"
        assert all(r["right"] <= width+1 for r in dimensions["regions"]), dimensions
        if width == 360:
            assert dimensions["regions"][0]["scroll"] > dimensions["regions"][0]["client"], dimensions
        # The wide, keyboard-accessible table must stay inside its own scrollport even when expanded.
        page.locator("#tableSummary").click()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "open table overflow"
        page.locator("#tableSummary").click()
        assert page.locator("#heatmap tbody tr").count()==93
        page.select_option("#author","guest")
        assert page.locator("#count").inner_text()=="22 / 403"
        assert page.locator("#inspect").get_by_text("Fuera del conjunto filtrado",exact=False).count()==1
        page.select_option("#author","unknown")
        assert page.locator("#count").inner_text()=="10 / 403"
        page.click("#reset")
        page.select_option("#quality","zero")
        assert page.locator("#count").inner_text()=="3 / 403"
        assert page.locator("#grid .cell:not(.dim)").count()==3
        # Dimmed but readable elements remain part of the keyboard-accessible catalogue.
        contrast=page.locator('.cell.dim').first.evaluate("""e => {
          const lum=c=>{const s=c.match(/[\\d.]+/g).slice(0,3).map(x=>+x/255).map(x=>x<=0.04045?x/12.92:((x+0.055)/1.055)**2.4);
            return 0.2126*s[0]+0.7152*s[1]+0.0722*s[2]};
          const c=getComputedStyle(e),a=lum(c.color),b=lum(c.backgroundColor);
          return (Math.max(a,b)+0.05)/(Math.min(a,b)+0.05);
        }""")
        assert contrast>=4.5, contrast
        page.select_option("#quality","")
        page.select_option("#season","14")
        assert page.locator("#count").inner_text()=="13 / 403"
        assert page.locator('#heatmap tr[data-season="14"][data-population="Total"] td').first.inner_text()=="13"
        assert page.locator('#heatmap tr[data-season="1"][data-population="Total"] td[data-family="arboles"]').inner_text()=="—"
        page.fill("#search","no matching record")
        assert page.locator("#count").inner_text()=="0 / 403"
        assert page.locator("#empty").is_visible()
        page.click("#reset")
        target=page.locator('[data-id="S01E02"]')
        if width<768:
            target.tap()
        else:
            target.focus();page.keyboard.press("Enter")
        assert page.locator(".episode-id").inner_text()=="S01E02"
        target.focus();page.keyboard.press("ArrowRight")
        assert page.locator(".episode-id").inner_text()=="S01E03"
        page.evaluate("""window.dispatchEvent(new CustomEvent('adl:select-observation',{
          detail:{version:1,datasetId:'bob-ross',observationId:'S09E10',source:'test'}
        }))""")
        assert page.locator(".episode-id").inner_text()=="S09E10"
        assert "los 67 indicadores" in page.locator("#inspect").inner_text()
        assert "#observation=S09E10" in page.url
        page.reload()
        assert page.locator(".episode-id").inner_text()=="S09E10"
        page.select_option("#mode","cluster")
        assert page.locator('[data-id="S09E10"] .mark').inner_text()=="4"
        page.select_option("#metric","euclidean")
        assert page.locator('[data-id="S09E10"] .mark').inner_text()==str(next(r for r in DATA["episodes"] if r["id"]=="S09E10")["clusters"]["euclidean"]+1)
        page.select_option("#clusterFilter","none")
        assert page.locator("#count").inner_text()=="22 / 403"
        page.click("#reset")
        pair=next(i for i,p in enumerate(DATA["pairs"]) if p["observed"]>0 and p["observed"]<5)
        page.select_option("#pair",str(pair))
        page.click("#applyPair")
        n=DATA["pairs"][pair]["observed"]
        assert page.locator("#count").inner_text()==f"{n} / 403"
        with tempfile.TemporaryDirectory() as tmp:
            with page.expect_download() as dl: page.click("#export")
            f=Path(tmp)/"export.csv";dl.value.save_as(f)
            with f.open(encoding="utf-8-sig",newline="") as file: rows=list(csv.DictReader(file))
            assert len(rows)==n and all(r["guest"]=="0" and r["dataset_hash"]==DATA["datasetHash"] for r in rows)
            with page.expect_download() as dl: page.click("#exportGrid")
            svg=Path(tmp)/"grid.svg";dl.value.save_as(svg)
            root=ElementTree.parse(svg).getroot()
            assert len(root.findall(".//{http://www.w3.org/2000/svg}rect"))==404
        page.click("#reset")
        page.select_option("#mode","rarity")
        page.locator('[data-id="S01E02"]').click()
        page.click("#sameProfile")
        support=next(r for r in DATA["episodes"] if r["id"]=="S01E02")["profileSupport"]
        assert page.locator("#count").inner_text()==f"{support} / 403"
        page.click("#reset")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if args.screenshots:
            args.screenshots.mkdir(parents=True,exist_ok=True)
            page.locator("#explorer").scroll_into_view_if_needed()
            page.screenshot(path=args.screenshots/f"atlas-{width}.png")
            if width in (360,1280):
                page.locator("#source").scroll_into_view_if_needed()
                page.screenshot(path=args.screenshots/f"atlas-source-{width}.png")
        assert not errors, errors
        assert not requests, requests
        print(f"PASS {width}px: 403 cells, offline, filters, empty, guest/zeros, tap/keyboard, events, reload, clusters, pairs, CSV and SVG")
        nojs = browser.new_page(viewport={"width":width,"height":850},java_script_enabled=False)
        nojs.goto(URL)
        assert nojs.locator("noscript a").count()==2
        assert nojs.locator("noscript a").first.is_visible()
        assert nojs.evaluate("document.documentElement.scrollWidth <= innerWidth")
        nojs.close()
        context.close()
    browser.close()
