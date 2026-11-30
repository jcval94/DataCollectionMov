"""Actual-browser acceptance; screenshots and JSON evidence only after observed checks."""
import argparse, csv, io, json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from static_qa import PAGES, E, V, ROOT
from build_hf03 import configs

def run(browser, out):
    results=[]
    for width in (360,1280):
        context=browser.new_context(viewport={'width':width,'height':900},has_touch=width==360,device_scale_factor=1,offline=True,accept_downloads=True)
        for target in PAGES:
            p=context.new_page();errors=[];net=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
            p.goto(target.as_uri())
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), (target,width)
            assert p.locator('html').get_attribute('lang')
            assert p.locator('img:not([alt])').count()==0
            # Browser focus and all integrated marks/exports; specialized modules have their own acceptance harnesses.
            n=0
            if p.locator('#adl-report-charts').count():
                for conf in configs(target):
                    c=conf['chart'];fig=p.locator('#'+c['chart_id'])
                    expect(fig.locator('svg[role=group]')).to_have_count(1)
                    expect(fig.locator('[data-adl-fallback]')).to_be_hidden()
                    for view in conf['views']:
                        if len(conf['views'])>1:fig.get_by_role('combobox').select_option(view['id'])
                        mark=fig.locator('[data-mark-id]').first
                        mark.scroll_into_view_if_needed()
                        mark.focus();expect(mark).to_be_focused();mark.press('Enter')
                        expect(mark).to_have_attribute('aria-pressed','true')
                        if width==360:mark.tap()
                        else:mark.click()
                        expect(mark).to_have_attribute('aria-pressed','true')
                        with p.expect_download() as dl:fig.get_by_role('button',name='Exportar JSON').click()
                        data=json.loads(Path(dl.value.path()).read_text())
                        assert data['chart']['chart_id']==c['chart_id'] and data['chart']['dataset_hash']==c['dataset_hash']
                        assert data['view_id']==view['id'] and data['context']['n']==view['context']['n']
                        assert len(data['rows'])==len(view['rows'])
                        for row,expected in zip(data['rows'],view['rows']):
                            assert all(row[f['key']]==expected.get(f['key']) for f in conf['fields'])
                        with p.expect_download() as dl:fig.get_by_role('button',name='Exportar CSV').click()
                        assert len(list(csv.DictReader(io.StringIO(Path(dl.value.path()).read_text(encoding='utf-8-sig')))))==len(view['rows'])
                    n+=1
            if target==V/'clusters/index.html':
                p.locator('a[href="../atlas/index.html#observation=S09E10"]').first.click()
                expect(p.locator('.episode-id')).to_have_text('S09E10')
                p.reload();expect(p.locator('.episode-id')).to_have_text('S09E10')
                p.go_back();expect(p.locator('#grid')).to_be_attached()
            assert not errors and not net,(target,width,errors,net)
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),(target,width,'after interactions')
            p.evaluate('window.scrollTo(0,0)')
            key=str(target.relative_to(ROOT)).replace('/','--').replace('.html','')
            p.screenshot(path=str(out/f'{key}-{width}.png'))
            results.append({'page':str(target.relative_to(ROOT)),'width':width,'integrated_charts':n,'result':'PASS','screenshot':f'{key}-{width}.png'})
            p.close()
            if n:
                offline=browser.new_page(viewport={'width':width,'height':900},java_script_enabled=False,offline=True)
                offline.goto(target.as_uri())
                for c in configs(target):expect(offline.locator('#'+c['chart']['chart_id']+' [data-adl-fallback]')).to_be_visible()
                offline.close()
        context.close()
    (out/'browser_current.json').write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--chromium');a.add_argument('--out',type=Path,required=True);args=a.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox'])
        run(browser,args.out);browser.close()
