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
from playwright.sync_api import sync_playwright, Error as PlaywrightError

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
assert release['counts']=={'beginner':3,'medium':3,'hard':3,'expert':4}
assert {key:value['count'] for key,value in release['practice_library'].items()}=={'beginner':500,'medium':20,'hard':16,'expert':8}
for name,digest in release['review_files_sha256'].items(): assert sha((PROJECT/name).read_bytes())==digest
pilot=json.loads((PROJECT/'pilot-content.json').read_text())['samples']
senses=json.loads((PROJECT/'local-meanings.json').read_text())['senses']
assert len(pilot)==13 and len(senses)==47
art=json.loads((PROJECT/'storybook-art.json').read_text())
assert len(art['assets'])==8
embedded={sha(base64.b64decode(value)) for value in re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',doc.styles[0]+doc.scripts[0])}
assert {asset['sha256'] for asset in art['assets']} <= embedded
audio=json.loads((PROJECT/'audio/manifest.json').read_text())
assert sha((PROJECT/'audio/manifest.json').read_bytes())==release['audio']['manifest_sha256']
assert audio['coverage']=={'readings':557,'wordOccurrences':3548,'meanings':47,'examples':47,'questions':20}
assert len(audio['records'])==1422 and len(audio['bindings'])==4239
for record in audio['records'].values():
    data=(PROJECT/record['src']).read_bytes()
    assert sha(data)==record['sha256'] and len(data)==record['bytes']
offline=(PROJECT/'offline.html').read_bytes()
assert sha(offline)==release['offline_html_sha256']
pack=json.loads(re.search(r'<template id="read-good-audio-pack">(.*?)</template>',offline.decode()).group(1))
assert len(pack)==1422
for record in audio['records'].values():assert sha(base64.b64decode(pack[record['src']].split(',',1)[1]))==record['sha256']


class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

@contextmanager
def location():
    if args.base_url: yield args.base_url.rstrip('/')+'/';return
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(ROOT)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try: yield f'http://127.0.0.1:{server.server_port}/'
    finally: server.shutdown();server.server_close()

file_check={'status':'not_run'}
checks=[]; errors=[]; failed=[]; external=[]; screenshots=[]; axe_scans=0; live_matches={}
with location() as base:
    if args.base_url:
        files=['index.html','projects/read-good/index.html','projects/read-good/method.html','projects/read-good/release.json','projects/read-good/testing-notes.txt','projects/read-good/OFL.txt','projects/read-good/THIRD-PARTY-NOTICES.txt','projects/read-good/preview.png','projects/read-good/verification.json','projects/read-good/beginner-preview.png','projects/read-good/medium-preview.png','projects/read-good/hard-preview.png','projects/read-good/expert-preview.png']
        files += ['projects/read-good/'+name for name in release['review_files_sha256']]
        files += ['projects/read-good/comparison.html'] + ['projects/read-good/'+level+'-before.png' for level in ['beginner','medium','hard','expert']]
        files += ['projects/read-good/'+level+'-'+str(width)+'.png' for level in ['beginner','medium','hard','expert'] for width in [390,820]]
        files += ['projects/read-good/beginner-mobile-before.png','projects/read-good/storybook-reference.png','projects/read-good/offline.html','projects/read-good/audio/manifest.json','projects/read-good/audio/NARRATION-NOTICES.txt','projects/read-good/art-keyboard-focus.png']
        sampled_audio=['reading:b-lamp','word:b-lamp:2','meaning:lamp-object','example:lamp-object','reading:h-garden','reading:e-email']
        files += ['projects/read-good/'+audio['records'][audio['bindings'][key]]['src'] for key in sampled_audio]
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
        def level(page,name):
            page.get_by_role('button',name=re.compile('Reading level')).click()
            page.get_by_role('button',name=re.compile('^'+name+'.*guided samples')).click()
        def next_reading(page):
            page.get_by_role('button',name=re.compile('^Next (sentence|passage|document)$')).click()
        def open_meaning(page):
            button=page.get_by_role('button',name='Word meaning',exact=True)
            if button.get_attribute('aria-expanded')!='true': button.click()
        def scan(page):
            global axe_scans
            if not args.axe_path: return
            if not page.evaluate('Boolean(window.axe)'): page.add_script_tag(content=args.axe_path.read_text())
            result=page.evaluate('async()=>await axe.run(document,{runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21aa","wcag22aa"]}})')
            assert not result['violations'],result['violations'];axe_scans+=1
        for width,height in [(320,700),(390,844),(820,1180),(1440,1000)]:
            context=browser.new_context(viewport={'width':width,'height':height},reduced_motion='reduce')
            page=context.new_page()
            page.on('pageerror',lambda error:errors.append(str(error)))
            page.on('response',lambda r:failed.append({'path':urlsplit(r.url).path,'status':r.status}) if r.status>=400 else None)
            requests=[]
            page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
            assert page.goto(base+PATH).status==200
            page.evaluate('document.fonts.ready')
            assert page.locator('.sentence-text').inner_text()=='The lamp gives us light.'
            assert page.evaluate('document.fonts.check(\'16px "Nunito Sans"\')')
            assert len(requests)==1, requests
            page.keyboard.press('Tab');assert page.get_by_role('link',name='Skip to reading').evaluate('(e)=>document.activeElement===e')
            sizes=[]
            for name,count,unit,structure in [('Beginner',3,'Story','.book-spread'),('Medium',3,'Activity','.workbook-binding'),('Hard',3,'Story','.journal-layout'),('Expert',4,'Document','.document-frame')]:
                if name!='Beginner': level(page,name)
                assert page.locator(structure).is_visible()
                assert page.locator('.sentence-count').text_content()==f'{unit} 1 of {count}'
                sizes.append(page.locator('.sentence-text').first.evaluate('(e)=>parseFloat(getComputedStyle(e).fontSize)'))
                image=f'{name.lower()}-{width}.png';page.mouse.move(0,0)
                page.screenshot(path=str(args.output_dir/image),full_page=True);screenshots.append(image)
                open_meaning(page)
                assert page.locator('#word-meaning .definition').is_visible()
                page.get_by_role('button',name=re.compile('Think about it')).click()
                question=next(x for x in pilot if x['level']==name.lower())['questions'][0]
                wrong=(question['answer']+1)%len(question['choices'])
                page.get_by_label(question['choices'][wrong],exact=True).check()
                assert 'Have another look' in page.locator('.answer-feedback').first.text_content()
                assert page.get_by_role('button',name=re.compile('^Next ')).is_enabled()
                page.get_by_text('Explore the explanation',exact=True).first.click()
                scan(page)
                page.get_by_role('button',name='Close word meaning').click()
                page.get_by_role('button',name=re.compile('Think about it')).click()
                for i in range(count):
                    assert page.evaluate('document.documentElement.scrollWidth')<=width
                    scan(page)
                    for label in ['Say word','Next '+('document' if name=='Expert' else 'passage' if name=='Hard' else 'sentence')]:
                        box=page.get_by_role('button',name=label,exact=True).bounding_box()
                        assert box['height']>=44 and box['width']>=44
                    if name=='Expert' and i==2:
                        assert page.get_by_role('table').is_visible()
                        page.get_by_role('button',name='Hear 09:30',exact=True).click()
                        assert page.get_by_role('button',name='Hear 09:30',exact=True).get_attribute('aria-pressed')=='true'
                    if name=='Expert' and i==3:
                        open_meaning(page)
                        parks=page.get_by_role('button',name='Hear park',exact=True)
                        parks.nth(0).click();place=page.locator('#word-meaning .definition').text_content()
                        parks.nth(1).click();assert page.locator('#word-meaning .definition').text_content()!=place
                    next_reading(page)
                page.get_by_role('button',name='Reading options',exact=True).click()
                page.get_by_label('Extra large',exact=True).check();page.get_by_label('Slower',exact=True).check();page.get_by_label('High contrast',exact=True).check()
                page.keyboard.press('Escape')
                assert page.get_by_role('button',name='Reading options',exact=True).evaluate('(e)=>document.activeElement===e')
                open_meaning(page)
                page.get_by_role('button',name=re.compile('Think about it')).click()
                assert page.evaluate('document.documentElement.scrollWidth')<=width
                scan(page)
                page.get_by_role('button',name='Close word meaning').click()
                page.get_by_role('button',name=re.compile('Think about it')).click()
                page.get_by_role('button',name='Reading options',exact=True).click()
                page.get_by_label('Standard' if name=='Expert' else 'Large',exact=True).check();page.get_by_label('High contrast',exact=True).uncheck()
                page.keyboard.press('Escape')
            assert sizes[0]>sizes[1]>sizes[2]>sizes[3] and sizes[3]==16
            page.get_by_role('button',name=re.compile('Read aloud')).click()
            assert page.get_by_text('Read the document to yourself. No microphone needed.').is_visible()
            context.set_offline(True);next_reading(page)
            assert page.locator('.sentence-count').text_content()=='Document 2 of 4'
            # Only preferences may be persisted; no answers or word-selection history.
            assert page.evaluate('Object.keys(localStorage)')==['read-good-preferences']
            external.extend(u for u in requests if urlsplit(u).netloc!=urlsplit(base).netloc)
            context.close()
            checks.append(f'{width}px: all 13 guided samples, four distinct structures, context meanings, optional wrong-answer continuation, table times, large controls, enlarged/high-contrast support panels, keyboard, microphone-free and offline continuation')
        # Operate the reference-led book with all art inline and networking disabled.
        context=browser.new_context(viewport={'width':1672,'height':941})
        page=context.new_page();page.goto(base+PATH);page.evaluate('document.fonts.ready')
        assert page.locator('.book-reading #word-meaning').is_visible()
        assert page.locator('#meaning-title').text_content()=='lamp'
        assert page.get_by_role('button',name='Back sentence',exact=True).is_disabled()
        page.get_by_role('button',name='Text size',exact=True).click();page.keyboard.press('Escape')
        assert page.get_by_role('button',name='Text size',exact=True).evaluate('(e)=>document.activeElement===e')
        page.get_by_role('button',name='Help with reading',exact=True).click();assert page.locator('#story-help').is_visible()
        page.keyboard.press('Escape');assert page.get_by_role('button',name='Help with reading',exact=True).evaluate('(e)=>document.activeElement===e')
        page.mouse.move(0,0);page.locator('body').click(position={'x':1,'y':1});page.evaluate('window.scrollTo(0,0)')
        image='storybook-reference-1672.png';page.screenshot(path=str(args.output_dir/image),full_page=True);screenshots.append(image)
        context.set_offline(True)
        for title in ['cat','ball','lamp']:
            next_reading(page)
            assert page.locator('.storybook-picture-window img').evaluate('async(e)=>{await e.decode();return e.naturalWidth>1000 && e.src.startsWith("data:image/webp;base64,")}')
            assert page.locator('#meaning-title').text_content()==title
            scan(page)
        next_reading(page);page.get_by_role('button',name='Back sentence',exact=True).click()
        assert page.locator('.sentence-text').inner_text()=='The lamp gives us light.'
        context.close();checks.append('Reference storybook: integrated local meaning, Back, header settings/help focus, all three illustrations decode offline from embedded WebP with no image service')
        context=browser.new_context()
        context.add_init_script('const Native=window.Audio;window.__bookMedia=[];window.Audio=function(){const media=new Native();window.__bookMedia.push(media);return media;}')
        page=context.new_page();page.goto(base+'projects/read-good/offline.html');context.set_offline(True)
        page.get_by_role('button',name='Read sentence',exact=True).click()
        page.wait_for_function('window.__bookMedia[0]?.currentTime > 0.2')
        assert page.evaluate("window.__bookMedia[0].src.startsWith('data:audio/mpeg;base64,')")
        next_reading(page);assert page.locator('.sentence-text').inner_text()=='The cat can sit.'
        context.close();checks.append('Full offline HTML plays embedded MP3 after networking is disabled and continues to the next illustrated reading')
        context=browser.new_context(offline=True)
        context.add_init_script('const Native=window.Audio;window.__bookMedia=[];window.Audio=function(){const media=new Native();window.__bookMedia.push(media);return media;}')
        try:
            page=context.new_page();page.goto((PROJECT/'offline.html').as_uri())
            assert page.locator('.sentence-text').inner_text()=='The lamp gives us light.'
            assert page.locator('.book-reading #word-meaning').is_visible()
            page.get_by_role('button',name='Hear meaning',exact=True).click()
            page.wait_for_function("window.__bookMedia?.[0]?.currentTime > 0.05")
            assert page.evaluate("window.__bookMedia[0].src.startsWith('data:audio/mpeg;base64,')")
            next_reading(page)
            assert page.locator('.sentence-text').inner_text()=='The cat can sit.'
            assert page.locator('.storybook-picture-window img').evaluate('async(e)=>{await e.decode();return e.naturalWidth>1000}')
            page.get_by_role('button',name='Back sentence',exact=True).click()
            assert page.locator('#meaning-title').text_content()=='lamp'
            file_check={'status':'PASS','networking':'disabled'}
            checks.append('Full offline file URL works without networking: embedded MP3 actually plays, art, meanings and forward/back reading remain usable')
        except PlaywrightError as error:
            if 'ERR_BLOCKED_BY_ADMINISTRATOR' not in str(error): raise
            file_check={'status':'blocked_by_browser_policy','reason':'Managed Chromium blocks file URL navigation; local HTTP and offline continuation are verified separately'}
            checks.append('File URL navigation blocked by managed browser policy; local HTTP and offline continuation remain verified')
        finally: context.close()
        context=browser.new_context(viewport={'width':1440,'height':1000})
        context.add_init_script('''const Native=window.Audio;window.__bookMedia=[];window.Audio=function(){const a=new Native();window.__bookMedia.push(a);return a;};Object.defineProperty(window,'speechSynthesis',{value:undefined});window.SpeechSynthesisUtterance=undefined;''')
        page=context.new_page();page.goto(base+PATH)
        page.get_by_role('button',name='Read sentence',exact=True).click()
        page.wait_for_function('window.__bookMedia[0]?.currentTime > 0.3')
        assert page.evaluate('window.__bookMedia[0].playbackRate')==.85
        assert page.evaluate('window.__bookMedia[0].preservesPitch')
        assert page.evaluate('window.__bookMedia[0].duration')>1
        page.wait_for_function("document.querySelector('.feedback').textContent==='Your turn, at your own pace.'")
        page.get_by_role('button',name='Explore lamp illustration',exact=True).focus()
        page.keyboard.press('Enter')
        assert page.locator('#meaning-title').text_content()=='lamp'
        image='art-keyboard-focus-1440.png';page.screenshot(path=str(args.output_dir/image),full_page=True);screenshots.append(image)
        context.close();checks.append('Actual same-origin MP3 decodes, advances and ends with browser synthesis absent; selected speed and pitch preservation verified; object keyboard selection opens the external meaning panel')
        checks.append('All 1,422 local MP3 hashes and all 1,422 embedded offline assets verified; 4,239 exact content bindings; live MP3 hash checks sample six asset types')
        # A remote-only speech constructor must not be instantiated.
        context=browser.new_context()
        context.add_init_script('''window.__micStarts=0;window.SpeechRecognition=class{constructor(){window.__micStarts++}start(){window.__micStarts++}};window.webkitSpeechRecognition=undefined;''')
        page=context.new_page();page.goto(base+PATH)
        page.get_by_role('button',name=re.compile('Read aloud')).click()
        page.get_by_role('button',name='Check microphone option',exact=True).click()
        assert page.locator('.mic-note').is_visible()
        assert page.evaluate('window.__micStarts')==0
        page.get_by_role('button',name='Next sentence',exact=True).click()
        assert page.locator('.sentence-text').inner_text()=='The cat can sit.'
        context.close();checks.append('Remote-only recognition stays disabled; no constructor or microphone start; Next remains available')
        page=browser.new_page(viewport={'width':390,'height':844})
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(base+'index.html')
        page.locator('.start-grid a[href="projects/read-good/index.html"]').click()
        assert page.locator('.sentence-text').inner_text()=='The lamp gives us light.'
        page.goto(base+'projects/read-good/method.html')
        assert page.get_by_role('heading',name='What to try first',exact=True).is_visible()
        page.get_by_role('link',name='Start reading',exact=True).click()
        page.locator('.sentence-text').wait_for(state='visible')
        assert page.locator('.sentence-text').count()==1
        page.goto(base+'projects/read-good/content-review.html')
        assert page.locator('article').count()==13
        assert page.get_by_role('heading',name='Review the reading content',exact=True).is_visible()
        scan(page)
        page.goto(base+'projects/read-good/audio-review.html')
        assert page.get_by_role('heading',name='Listen to the book narrator',exact=True).is_visible()
        assert page.locator('audio').count()==6
        scan(page)
        page.goto(base+'projects/read-good/comparison.html')
        assert page.get_by_role('heading',name='Before and after',exact=True).is_visible()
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
        page.close();checks.append('Both gallery entry points, thumbnail, testing guide, independent content-review page, before/after comparison and 14 existing instrument filters work')
        page=browser.new_page(java_script_enabled=False)
        page.goto(base+PATH)
        assert page.get_by_role('heading',name='Read Good',exact=True).is_visible()
        assert page.get_by_text('The lamp gives us light.',exact=True).is_visible()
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
    'human_test_results':'Not recorded','file_url_check':file_check,
}
(args.output_dir/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
