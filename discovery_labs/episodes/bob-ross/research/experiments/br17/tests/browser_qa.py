"""Real browser QA; do not mark flags on failed launch. Optional Chromium executable."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
def main():
    p=argparse.ArgumentParser();p.add_argument('--chromium');p.add_argument('--screenshots',type=Path);a=p.parse_args()
    with sync_playwright() as pw:
        opts={'args':['--no-sandbox']}
        if a.chromium:opts['executable_path']=a.chromium
        browser=pw.chromium.launch(**opts)
        for width in (360,1280):
            page=browser.new_page(viewport={'width':width,'height':900},accept_downloads=True)
            errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
            page.wait_for_selector('#mosaic button')
            assert page.locator('#mosaic button').count()==403
            assert page.locator('#view-summary').inner_text().startswith('29 motivos')
            assert page.locator('#ego circle').count()>1
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
            for id in ['br17-representation','br17-motifs','br17-seasons']:assert page.locator('#'+id+' svg').count()>0
            page.select_option('#focus','S09E10');assert 'No hay vecinos' in page.locator('#pair').inner_text()
            page.select_option('#relation','same');assert 'Hamming = 0' in page.locator('#pair').inner_text()
            page.select_option('#scenario','guest_content');assert '9/22' in page.locator('#view-summary').inner_text()
            page.locator('#reset').click();page.select_option('#focus','S01E01')
            page.locator('#neighbors button[data-id="S02E10"]').click();assert 'BUSHES' in page.locator('#pair').inner_text()
            page.locator('#neighbors button[data-id="S02E10"]').focus();page.keyboard.press('Enter')
            assert page.locator('#pair a').first.get_attribute('href').endswith('#observation=S01E01')
            with page.expect_download() as info:page.locator('#download').click()
            assert info.value.suggested_filename.endswith('.csv')
            assert not errors,errors
            if a.screenshots:
                a.screenshots.mkdir(parents=True,exist_ok=True);page.screenshot(path=str(a.screenshots/f'br17-{width}.png'),full_page=True)
            page.close()
        browser.close()
if __name__=='__main__':main()
