"""Per-page browser acceptance; always capture and report failures, not just successes."""
import argparse, csv, io, json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from static_qa import PAGES, V, ROOT
from build_hf03 import configs

def interactions(p, target, width, result, out, key):
    downloads = 0
    for conf in configs(target):
        c=conf['chart'];fig=p.locator('#'+c['chart_id'])
        state={'chart':c['chart_id'],'checked_views':[],'stage':'mount'}
        result['charts'].append(state)
        try:
            expect(fig.locator('svg[role=group]')).to_have_count(1)
            expect(fig.locator('[data-adl-fallback]')).to_be_hidden()
            for view in conf['views']:
                state['stage']='view '+view['id']
                if len(conf['views'])>1:fig.get_by_role('combobox').select_option(view['id'])
                mark=fig.locator('[data-mark-id]').first
                mark.scroll_into_view_if_needed()
                p.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
                fig.locator('.adl-chartbox').focus();p.keyboard.press('Tab');expect(mark).to_be_focused();p.keyboard.press('Enter')
                expect(mark).to_have_attribute('aria-pressed','true')
                if width==360:mark.tap()
                else:mark.click()
                expect(mark).to_have_attribute('aria-pressed','true')
                # Chromium LocalFrame::ShouldThrottleDownload limits bursts to 10 requests
                # per frame in 1 second; previous runs consistently failed request 11.
                # Pace normal user actions without disabling browser protections or skipping any view.
                if downloads and downloads % 8 == 0:
                    p.wait_for_timeout(1100)
                state['stage']='JSON '+view['id']
                with p.expect_download(timeout=6000) as dl:fig.get_by_role('button',name='Exportar JSON').click()
                downloads += 1
                data=json.loads(Path(dl.value.path()).read_text())
                assert data['chart']['chart_id']==c['chart_id'] and data['chart']['dataset_hash']==c['dataset_hash']
                assert data['view_id']==view['id'] and data['context']['n']==view['context']['n']
                assert len(data['rows'])==len(view['rows'])
                for row,expected in zip(data['rows'],view['rows']):
                    assert all(row[f['key']]==expected.get(f['key']) for f in conf['fields'])
                state['stage']='CSV '+view['id']
                with p.expect_download(timeout=6000) as dl:fig.get_by_role('button',name='Exportar CSV').click()
                assert len(list(csv.DictReader(io.StringIO(Path(dl.value.path()).read_text(encoding='utf-8-sig')))))==len(view['rows'])
                downloads += 1
                state['checked_views'].append(view['id'])
                result['download_count']=downloads
            state['status']='PASS'
        except Exception as exc:
            state['status']='FAIL';state['error']=str(exc)[:1000];result['issues'].append(c['chart_id']+': '+state['stage']+' '+str(exc)[:500])
        # Capture the chart independent of downloads/results.
        try:
            fig.locator('svg[role=group]').screenshot(path=str(out/f'{key}-{c["chart_id"]}-{width}.png'),timeout=5000)
        except Exception as exc:result['issues'].append('chart capture: '+str(exc)[:400])

def run(browser, out):
    results=[]
    # Layout and initial captures for every page come first; subsequent failures cannot suppress them.
    for width in (360,1280):
        for target in PAGES:
            key=str(target.relative_to(ROOT)).replace('/','--').replace('.html','')
            res={'page':str(target.relative_to(ROOT)),'width':width,'charts':[],'issues':[]}
            results.append(res)
            context=browser.new_context(viewport={'width':width,'height':900},has_touch=width==360,device_scale_factor=1,accept_downloads=True)
            context.route('http**',lambda route:route.abort())
            p=context.new_page();p.set_default_timeout(7000);errors=[];net=[]
            p.on('pageerror',lambda e:errors.append(str(e)))
            p.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
            try:
                p.goto(target.as_uri())
                res['width_actual']=p.evaluate('innerWidth');res['scroll_width']=p.evaluate('document.documentElement.scrollWidth')
                p.screenshot(path=str(out/f'{key}-{width}.png'))
                res['screenshot']=f'{key}-{width}.png'
                if res['scroll_width']>res['width_actual']+1:
                    res['issues'].append('global overflow')
                    res['overflow_elements']=p.evaluate("""() => Array.from(document.querySelectorAll('body *')).filter(e=> {
                       let r=e.getBoundingClientRect();return r.right>innerWidth+1 && !e.closest('.scroll-grid,.table-scroll,.scroll,.adl-scroll');
                    }).slice(0,35).map(e=>({tag:e.tagName,id:e.id,cls:String(e.className).slice(0,100),right:e.getBoundingClientRect().right}))""")
                if not p.locator('html').get_attribute('lang'):res['issues'].append('missing lang')
                if p.locator('img:not([alt])').count():res['issues'].append('missing img alt')
                if p.locator('#adl-report-charts').count():
                    interactions(p,target,width,res,out,key)
                    offline=browser.new_page(viewport={'width':width,'height':900},java_script_enabled=False,offline=True)
                    try:
                        offline.goto(target.as_uri())
                        for c in configs(target):expect(offline.locator('#'+c['chart']['chart_id']+' [data-adl-fallback]')).to_be_visible()
                        res['fallback']='PASS'
                    except Exception as exc:res['issues'].append('fallback '+str(exc)[:500])
                    finally:offline.close()
                if target==V/'clusters/index.html':
                    p.locator('a[href="../atlas/index.html#observation=S09E10"]').first.click()
                    expect(p.locator('.episode-id')).to_have_text('S09E10')
                    p.reload();expect(p.locator('.episode-id')).to_have_text('S09E10')
                    p.go_back();expect(p.locator('#grid')).to_be_attached()
                    res['atlas_navigation']='PASS'
            except Exception as exc:res['issues'].append(str(exc)[:1000])
            finally:
                res['errors']=errors;res['network']=net
                if errors or net:res['issues'].append('console/network error')
                res['status']='FAIL' if res['issues'] else 'PASS'
                print(res['status'],width,res['page'],res['issues'],flush=True)
                context.close()
                (out/'browser_current.json').write_text(json.dumps(results,indent=2)+'\n')
    return all(r['status']=='PASS' for r in results)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--chromium');a.add_argument('--out',type=Path,required=True);args=a.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox'])
        ok=run(browser,args.out);browser.close()
    raise SystemExit(0 if ok else 1)
