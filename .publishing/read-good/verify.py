#!/usr/bin/env python3
"""Same-lab checks of the published reading HTML; never records learner data."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from html.parser import HTMLParser
from contextlib import contextmanager
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
import argparse
import hashlib
import json
import shutil
import threading
import time
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'projects/read-good'
PATH = 'projects/read-good/index.html'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--base-url')
parser.add_argument('--output-dir', type=Path, required=True)
parser.add_argument('--revision', default='local-candidate')
parser.add_argument('--wait-seconds', type=int, default=0)
parser.add_argument('--axe-path', type=Path)
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()

class Document(HTMLParser):
    def __init__(self):
        super().__init__(); self.scripts=[]; self.styles=[]; self.active=None; self.external=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag in ['script','style']:
            self.active=tag; (self.scripts if tag=='script' else self.styles).append('')
        if tag in ['script','link','img','iframe','source']:
            for key in ['src','href']:
                if attrs.get(key): self.external.append(attrs[key])
    def handle_endtag(self, tag):
        if tag==self.active: self.active=None
    def handle_data(self, data):
        if self.active=='script': self.scripts[-1]+=data
        if self.active=='style': self.styles[-1]+=data

release=json.loads((PROJECT/'release.json').read_text())
html=(PROJECT/'index.html').read_bytes()
assert sha(html)==release['html_sha256']
doc=Document();doc.feed(html.decode())
assert len(doc.scripts)==len(doc.styles)==1
assert not doc.external, doc.external
assert sha(doc.scripts[0].encode())==release['source_js_sha256']
font_data='data:font/woff2;base64,'
import re, base64
encoded=re.search(r'data:font/woff2;base64,([A-Za-z0-9+/=]+)',doc.styles[0]).group(1)
assert sha(base64.b64decode(encoded))==release['font_sha256']
restored=doc.styles[0].replace(font_data+encoded,'/fonts/nunito-sans-latin.woff2')
assert sha(restored.encode())==release['source_css_sha256']
assert release['counts']=={'beginner':500,'medium':20,'hard':16,'expert':8}

class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

@contextmanager
def location():
    if args.base_url: yield args.base_url.rstrip('/')+'/';return
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try: yield f'http://127.0.0.1:{server.server_port}/'
    finally: server.shutdown();server.server_close()

checks=[]; errors=[]; failed=[]; external=[]; screenshots=[]; axe_scans=0; live_matches={}
with location() as base:
    if args.base_url:
        files=['index.html','projects/read-good/index.html','projects/read-good/method.html','projects/read-good/release.json','projects/read-good/testing-notes.txt','projects/read-good/OFL.txt','projects/read-good/THIRD-PARTY-NOTICES.txt','projects/read-good/preview.png','projects/read-good/verification.json','projects/read-good/beginner-preview.png','projects/read-good/medium-preview.png','projects/read-good/hard-preview.png','projects/read-good/expert-preview.png']
        end=time.monotonic()+args.wait_seconds
        while True:
            for name in files:
                if name in live_matches: continue
                try:
                    req=Request(base+name+'?read-good-release='+args.revision,headers={'User-Agent':'Read-Good-Publication-Check','Cache-Control':'no-cache'})
                    with urlopen(req,timeout=12) as response:
                        digest=sha(response.read())
                        if response.status==200 and digest==sha((ROOT/name).read_bytes()): live_matches[name]={'status':200,'sha256':digest}
                except Exception: pass
            if len(live_matches)==len(files): break
            if time.monotonic()>=end: raise AssertionError({'unmatched_live_files':sorted(set(files)-set(live_matches))})
            time.sleep(5)
        checks.append(f'{len(files)} live files match the exact checkout, including standalone HTML, style screenshots and homepage')
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,executable_path=shutil.which('chromium'),args=['--no-sandbox'])
        for width,height in [(320,700),(390,844),(820,1180),(1440,1000)]:
            context=browser.new_context(viewport={'width':width,'height':height},reduced_motion='reduce')
            page=context.new_page()
            page.on('pageerror',lambda error:errors.append(str(error)))
            page.on('response',lambda r:failed.append({'path':urlsplit(r.url).path,'status':r.status}) if r.status>=400 else None)
            requests=[]
            page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
            assert page.goto(base+PATH).status==200
            page.evaluate('document.fonts.ready')
            assert page.locator('.sentence-text').count()==1
            assert page.locator('.sentence-text').inner_text()=='The cat can sit.'
            assert page.evaluate('document.fonts.check(\'16px "Nunito Sans"\')')
            assert len(requests)==1, requests
            assert page.evaluate('document.documentElement.scrollWidth')<=width
            if args.axe_path:
                page.add_script_tag(content=args.axe_path.read_text())
                result=page.evaluate('async()=>await axe.run(document,{runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21aa","wcag22aa"]}})')
                assert not result['violations'],result['violations'];axe_scans+=1
            for label in ['Say word','Next sentence']:
                target=page.get_by_role('button',name=label,exact=True).bounding_box()
                assert target['height']>=44 and target['width']>=44
            image=f'reading-{width}.png';page.screenshot(path=str(args.output_dir/image),full_page=True);screenshots.append(image)
            page.get_by_role('button',name='Hear cat',exact=True).click()
            assert page.get_by_role('button',name='Hear cat',exact=True).get_attribute('aria-pressed')=='true'
            page.get_by_role('button',name='Next sentence',exact=True).click()
            assert page.locator('.sentence-text').inner_text()=='I see a red ball.'
            page.get_by_role('button',name='Reading options',exact=True).click()
            page.get_by_label('Extra large',exact=True).check();page.get_by_label('Slower',exact=True).check();page.get_by_label('High contrast',exact=True).check()
            page.keyboard.press('Escape')
            assert page.get_by_role('button',name='Reading options',exact=True).evaluate('(e)=>document.activeElement===e')
            assert page.evaluate('document.documentElement.scrollWidth')<=width
            page.reload();page.get_by_role('button',name='Reading options',exact=True).click()
            assert page.get_by_label('Extra large',exact=True).is_checked()
            page.get_by_role('button',name='Close reading options',exact=True).click()
            measured_sizes = []
            for name,count,unit in [('Beginner',500,'Sentence'),('Medium',20,'Sentence'),('Hard',16,'Sentence'),('Expert',8,'Paragraph')]:
                if name != 'Beginner':
                    page.get_by_role('button',name=re.compile('Reading level')).click()
                    page.get_by_role('button',name=re.compile('^'+name+'.*(sentences|paragraphs)')).click()
                assert page.locator('.sentence-count').text_content()==f'{unit} 1 of {count}'
                for enlarged in [False, True]:
                    page.get_by_role('button',name='Reading options',exact=True).click()
                    size = 'Extra large' if enlarged else 'Standard' if name == 'Expert' else 'Large'
                    page.get_by_label(size,exact=True).check()
                    page.get_by_label('High contrast',exact=True).set_checked(enlarged)
                    page.get_by_role('button',name='Close reading options',exact=True).click()
                    assert page.evaluate('document.documentElement.scrollWidth')<=width
                    if not enlarged:
                        measured_sizes.append(page.locator('.sentence-text').evaluate('(e)=>parseFloat(getComputedStyle(e).fontSize)'))
                        image=f'{name.lower()}-{width}.png'
                        page.mouse.move(0,0)
                        page.screenshot(path=str(args.output_dir/image),full_page=True);screenshots.append(image)
                    if args.axe_path:
                        if not page.evaluate('Boolean(window.axe)'): page.add_script_tag(content=args.axe_path.read_text())
                        result=page.evaluate('async()=>await axe.run(document,{runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21aa","wcag22aa"]}})')
                        assert not result['violations'],result['violations'];axe_scans+=1
                # Restore a level's default before moving to the next presentation.
                page.get_by_role('button',name='Reading options',exact=True).click()
                page.get_by_label('Standard' if name == 'Expert' else 'Large',exact=True).check()
                page.get_by_label('High contrast',exact=True).uncheck()
                page.get_by_role('button',name='Close reading options',exact=True).click()
            assert measured_sizes[0] > measured_sizes[1] > measured_sizes[2] > measured_sizes[3]
            assert measured_sizes[3] == 16
            assert abs(measured_sizes[2] - 3.6 * 16 * (0.62 if width <= 580 else 0.72)) < 0.02
            assert page.locator('.sentence-text').inner_text().count('.') >= 4
            assert page.locator('.sentence-text').evaluate('(e)=>getComputedStyle(e).fontFamily').startswith('"Segoe UI"')
            page.get_by_role('button',name=re.compile('Read aloud')).click()
            assert page.get_by_text('Read the paragraph to yourself. No microphone needed.').is_visible()
            page.get_by_role('button',name='Next paragraph',exact=True).click()
            assert page.locator('.sentence-count').text_content()=='Paragraph 2 of 8'
            context.set_offline(True)
            page.get_by_role('button',name='Next paragraph',exact=True).click()
            assert page.locator('.sentence-count').text_content()=='Paragraph 3 of 8'
            external.extend(u for u in requests if urlsplit(u).netloc!=urlsplit(base).netloc)
            context.close()
            checks.append(f'{width}px: embedded font, single sentence, controls, word selection, preferences, keyboard, four distinct sizes/styles, Expert paragraphs, no overflow, microphone-free and offline continuation')
        # A remote-only speech constructor must not be instantiated.
        context=browser.new_context()
        context.add_init_script('''window.__micStarts=0;window.SpeechRecognition=class{constructor(){window.__micStarts++}start(){window.__micStarts++}};window.webkitSpeechRecognition=undefined;''')
        page=context.new_page();page.goto(base+PATH)
        page.get_by_role('button',name=re.compile('Read aloud')).click()
        page.get_by_role('button',name='Check microphone option',exact=True).click()
        assert page.locator('.mic-note').is_visible()
        assert page.evaluate('window.__micStarts')==0
        page.get_by_role('button',name='Next sentence',exact=True).click()
        assert page.locator('.sentence-text').inner_text()=='I see a red ball.'
        context.close();checks.append('Remote-only recognition stays disabled; no constructor or microphone start; Next remains available')
        page=browser.new_page(viewport={'width':390,'height':844})
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(base+'index.html')
        page.locator('.start-grid a[href="projects/read-good/index.html"]').click()
        assert page.locator('.sentence-text').inner_text()=='The cat can sit.'
        page.goto(base+'projects/read-good/method.html')
        assert page.get_by_role('heading',name='What to try first',exact=True).is_visible()
        page.get_by_role('link',name='Start reading',exact=True).click()
        assert page.locator('.sentence-text').count()==1
        page.goto(base+'index.html#major-projects')
        assert page.locator('#read-good-project').is_visible()
        page.locator('#read-good-project img').scroll_into_view_if_needed()
        page.wait_for_function("document.querySelector('#read-good-project img').complete && document.querySelector('#read-good-project img').naturalWidth > 0")
        assert page.locator('#experiments .card').count()==14
        page.locator('[data-filter="attention"]').click()
        assert page.locator('#experiments .card:visible').count()==1
        page.locator('[data-filter="all"]').click()
        assert page.locator('#experiments .card:visible').count()==14
        page.locator('#read-good-project').screenshot(path=str(args.output_dir/'gallery-project.png'));screenshots.append('gallery-project.png')
        page.close();checks.append('Both gallery entry points, thumbnail, human-testing guide and 14 existing instrument filters work')
        page=browser.new_page(java_script_enabled=False)
        page.goto(base+PATH)
        assert page.get_by_role('heading',name='Read Good',exact=True).is_visible()
        assert page.get_by_text('The cat can sit.',exact=True).is_visible()
        page.close();checks.append('No-JavaScript fallback remains readable')
        browser.close()
assert not errors, errors
assert not failed, failed
assert not external, external
receipt={
    'status':'PASS','timestamp_utc':datetime.now(timezone.utc).isoformat(),
    'scope':'Same-lab standalone-HTML publication checks; no human test outcomes or independent device-speech validation',
    'revision':args.revision,'source_review_commit':release['source_commit'],
    'html_sha256':release['html_sha256'],'base_url':args.base_url or 'local HTTP',
    'checks':checks,'axe_scans':axe_scans,'axe_violations':0 if axe_scans else None,
    'javascript_errors':errors,'failed_http_responses':failed,'external_runtime_requests':external,
    'live_matches':live_matches,'screenshots':screenshots,
    'human_test_results':'Not recorded',
}
(args.output_dir/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
