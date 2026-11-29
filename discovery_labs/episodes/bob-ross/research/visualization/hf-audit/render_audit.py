#!/usr/bin/env python3
"""Read-only browser audit of the committed reports (local Chromium; no external links).
Run with Python Playwright and Chromium installed. Outputs only inside hf-audit/evidence.
"""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
EPISODE = HERE.parents[2]
OUT = HERE / 'evidence'
REPORTS = {f'hf-0{i}': EPISODE / f'human_feedback/HF-0{i}/v01/report.html' for i in range(3)}
REPORTS['guide'] = EPISODE / 'research_guide.v4.html'

def capture(page, path, label):
    page.screenshot(path=str(OUT / f'{label}.png'), animations='disabled')
    return f'evidence/{label}.png'

def run():
    result = {'scope': 'Local originals via file://, Chromium emulated viewport, not a physical device or the published reader',
              'pages': {}}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium'),
                                    args=['--no-sandbox'])
        result['browser_version'] = browser.version
        for name, path in REPORTS.items():
            result['pages'][name] = {}
            for width, height in [(360, 800), (1280, 900)]:
                ctx = browser.new_context(viewport={'width': width, 'height': height}, device_scale_factor=1,
                                          is_mobile=width == 360, has_touch=width == 360,
                                          reduced_motion='reduce', offline=True)
                page = ctx.new_page()
                errors = []
                failed = []
                page.on('pageerror', lambda exc: errors.append(str(exc)))
                page.on('requestfailed', lambda req: failed.append({'url': req.url, 'reason': req.failure}))
                page.goto(path.as_uri(), wait_until='load')
                page.locator('body').wait_for()
                stats = page.evaluate("""() => ({
                    width: innerWidth, document_width: document.documentElement.scrollWidth,
                    document_height: document.documentElement.scrollHeight,
                    lang: document.documentElement.lang, headings: [...document.querySelectorAll('h1,h2')].map(e=>e.textContent),
                    images: [...document.images].map(e=>({src:e.getAttribute('src'),loaded:e.complete && e.naturalWidth>0, alt:e.alt, rendered_width:e.getBoundingClientRect().width, natural_width:e.naturalWidth,
                       parent_width:e.parentElement.clientWidth, parent_scroll_width:e.parentElement.scrollWidth})),
                    local_broken: [...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
                    details:document.querySelectorAll('details').length,
                    scroll_regions:[...document.querySelectorAll('.chart-scroll,.scroll,.table-scroll,pre')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>({class:e.className,tag:e.tagName,client:e.clientWidth,scroll:e.scrollWidth,tabindex:e.getAttribute('tabindex')}))
                })""")
                stats['opening'] = capture(page, path, f'{name}-{width}-opening')
                stats['charts'] = []
                for index, img in enumerate(page.locator('img').all()):
                    # Bring the top of the visible figure into the viewport without auto-horizontal scrolling.
                    img.evaluate("e=>{const target=e.closest('figure')||e; target.scrollIntoView({block:'start',inline:'nearest'}); if(e.parentElement.classList.contains('chart-scroll'))e.parentElement.scrollLeft=0;}")
                    page.wait_for_timeout(100)
                    chart_id = Path(img.get_attribute('src')).stem
                    stats['charts'].append({'id':chart_id, 'screenshot':capture(page,path,f'{name}-{width}-{chart_id}')})
                    if img.evaluate("e=>e.parentElement.classList.contains('chart-scroll') && e.parentElement.scrollWidth>e.parentElement.clientWidth"):
                        parent = img.locator('..')
                        parent.focus()
                        parent.press('End')
                        page.wait_for_timeout(100)
                        parent.press('ArrowRight')
                        page.wait_for_timeout(100)
                        stats['charts'][-1]['keyboard_scroll_left_after_arrow_right'] = parent.evaluate('e=>e.scrollLeft')
                        parent.evaluate('e=>e.scrollLeft=e.scrollWidth')
                        page.wait_for_timeout(100)
                        stats['charts'][-1]['right_edge']=capture(page,path,f'{name}-{width}-{chart_id}-right')
                if name == 'guide':
                    choice = page.locator('#episode')
                    choice.scroll_into_view_if_needed()
                    choice.focus()
                    choice.press('End')
                    last = choice.input_value()
                    end_text = page.locator('#episode-detail').inner_text()
                    choice.select_option('S09E10')
                    zero_text = page.locator('#episode-detail').inner_text()
                    page.locator('#inspector').evaluate("e=>e.scrollIntoView({block:'start'})")
                    stats['inspector'] = {'options': choice.locator('option').count(), 'keyboard_end': last,
                        'end_detail':end_text, 'zero_detail':zero_text,
                        'screenshot':capture(page,path,f'guide-{width}-inspector-zero')}
                    first=page.locator('#br-01 summary')
                    first.focus()
                    first.press('Enter')
                    stats['guide_details_keyboard_open'] = page.locator('#br-01').get_attribute('open') is not None
                    pair=page.locator('#br-07 details summary')
                    pair.focus(); pair.press('Enter')
                    stats['pair_table_keyboard_open']=page.locator('#br-07 details').get_attribute('open') is not None
                    page.locator('#br-07 details').evaluate("e=>e.scrollIntoView({block:'start'})")
                    stats['pair_table_screenshot']=capture(page,path,f'guide-{width}-pair-table')
                    page.locator('#br-07 .result').evaluate("e=>e.scrollIntoView({block:'start'})")
                    stats['cabin_table_screenshot']=capture(page,path,f'guide-{width}-cabin')
                else:
                    alt=page.locator('details summary').first
                    alt.focus(); alt.press('Enter')
                    stats['alternative_keyboard_open'] = page.locator('details').first.get_attribute('open') is not None
                    stats['alternative_kind'] = 'raw JSON in pre, not a semantic table'
                    stats['alternative_screenshot'] = capture(page,path,f'{name}-{width}-alternative')
                stats['page_errors'] = errors
                stats['failed_requests'] = failed
                result['pages'][name][str(width)] = stats
                ctx.close()
        browser.close()
    (OUT / 'browser.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
if __name__ == '__main__':
    run()
