"""Real browser acceptance; no approval flags inferred from static tests."""
from pathlib import Path
import argparse
import json
from playwright.sync_api import sync_playwright, expect

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--chromium',required=True)
    ap.add_argument('--screenshots',type=Path)
    a=ap.parse_args()
    pagefile=Path(__file__).resolve().parents[1]/'index.html'
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=a.chromium,headless=True,args=['--no-sandbox'])
        for width in (360,1280):
            page=browser.new_page(viewport={'width':width,'height':850},accept_downloads=True,has_touch=width==360)
            errors=[]; network=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
            page.goto(pagefile.as_uri())
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            for ident in ['BR16-SUPPORT','BR16-NULL','BR16-MODEL']:
                f=page.locator('#'+ident)
                expect(f.locator('svg[role=group]')).to_have_count(1)
                expect(f.locator('[data-adl-fallback]')).to_be_hidden()
                mark=f.locator('[data-mark-id]').first
                mark.focus();expect(mark).to_be_focused()
                mark.press('Enter');expect(mark).to_have_attribute('aria-pressed','true')
                f.get_by_role('combobox').select_option('families_host_complete')
                if width==360:f.locator('[data-mark-id]').first.tap()
                with page.expect_download() as d:f.get_by_role('button',name='Exportar JSON').click()
                assert json.loads(Path(d.value.path()).read_text())['context']['n']==378
                with page.expect_download() as d:f.get_by_role('button',name='Exportar CSV').click()
                assert d.value.suggested_filename.endswith('.csv')
            assert not errors and not network,(errors,network)
            if a.screenshots:
                a.screenshots.mkdir(parents=True,exist_ok=True)
                page.screenshot(path=str(a.screenshots/f'br16-{width}.png'),full_page=True)
            page.close()
            static=browser.new_page(viewport={'width':width,'height':850},java_script_enabled=False)
            static.goto(pagefile.as_uri())
            for ident in ['BR16-SUPPORT','BR16-NULL','BR16-MODEL']:
                expect(static.locator('#'+ident+' [data-adl-fallback]')).to_be_visible()
            static.close()
        browser.close()
    print('PASS browser, 360/1280px, keyboard, tap, filters, downloads, no-JS')
if __name__=='__main__':main()
