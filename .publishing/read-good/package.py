#!/usr/bin/env python3
"""Export the reviewed Vite build as a single, offline-capable HTML document."""
from pathlib import Path
import argparse
import base64
import hashlib
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--dist', type=Path, required=True)
parser.add_argument('--source-commit', required=True)
parser.add_argument('--checks', type=Path)
args = parser.parse_args()
dist = args.dist.resolve()
out = ROOT / 'projects/read-good'
out.mkdir(parents=True, exist_ok=True)
page = (dist / 'index.html').read_text()
script_path = re.search(r'<script[^>]+src="([^"]+)"[^>]*></script>', page).group(1)
style_path = re.search(r'<link[^>]+href="([^"]+\.css)"[^>]*>', page).group(1)
script = (dist / script_path.lstrip('/')).read_text()
style = (dist / style_path.lstrip('/')).read_text()
font = (dist / 'fonts/nunito-sans-latin.woff2').read_bytes()
font_url = 'data:font/woff2;base64,' + base64.b64encode(font).decode()
assert '/fonts/nunito-sans-latin.woff2' in style
style = style.replace('/fonts/nunito-sans-latin.woff2', font_url)
page = re.sub(r'<script[^>]+src="[^"]+"[^>]*></script>', lambda _: '<script type="module">' + script.replace('</script', '<\\/script') + '</script>', page, count=1)
page = re.sub(r'<link[^>]+href="[^"]+\.css"[^>]*>', lambda _: '<style>' + style + '</style>', page, count=1)
page = page.replace('<title>', '<meta name="read-good-source-commit" content="' + args.source_commit + '">\n    <title>', 1)
page = page.replace('<div id="root"></div>', '<div id="root"></div>\n    <noscript><main style="max-width:40rem;margin:3rem auto;padding:1.5rem"><h1>Read Good</h1><p style="font-size:2rem">The lamp gives us light.</p><p>Interactive words need JavaScript. You can still read the sentence above.</p><p><a href="method.html">About this reading preview</a> · <a href="../../index.html">Back to the lab</a></p></main></noscript>')
assert not re.search(r'(?:src|href)="/(?:assets|fonts)/', page)
(out / 'index.html').write_text(page)
(out / 'OFL.txt').write_bytes((dist / 'fonts/OFL.txt').read_bytes())
review_files = ['audio-review.html','content-review.html','pilot-content.json','local-meanings.json','reading-collections.json','practice-library.json','storybook-art.json']
for name in review_files:
    (out / name).write_bytes((dist / name).read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()
audio=json.loads((dist/'audio/manifest.json').read_text())
shutil.copytree(dist/'audio',out/'audio',dirs_exist_ok=True)
pack={record['src']:'data:audio/mpeg;base64,'+base64.b64encode((dist/record['src']).read_bytes()).decode() for record in audio['records'].values()}
offline=page.replace('</body>', '<template id="read-good-audio-pack">'+json.dumps(pack,separators=(',',':'))+'</template></body>')
(out/'offline.html').write_text(offline)
release = {
    'release': 'read-good-natural-narration-v0.6.0',
    'source_repository': 'uberbestest/Reading-Practice-MVP',
    'source_commit': args.source_commit,
    'original_mvp_commit': 'e160cee6c8149d832598f30cb84d184899e0aa13',
    'format': 'Inline app, text, font and eight WebP illustrations; same-origin static MP3 assets. offline.html additionally embeds every recording for single-file use.',
    'html_sha256': sha(page.encode()),
    'offline_html_sha256':sha(offline.encode()),
    'audio':{'coverage':audio['coverage'],'files':len(audio['records']),'bytes':sum(r['bytes'] for r in audio['records'].values()),'manifest_sha256':sha((out/'audio/manifest.json').read_bytes()),'producer':audio['producer'],'listening_review':'Pending human review; synthesized voice candidate'},
    'source_js_sha256': sha(script.encode()),
    'source_css_sha256': sha((dist / style_path.lstrip('/')).read_bytes()),
    'font_sha256': sha(font),
    'counts': {key: value['count'] for key, value in json.loads((dist / 'reading-collections.json').read_text()).items()},
    'levels': json.loads((dist / 'reading-collections.json').read_text()),
    'practice_library': json.loads((dist / 'practice-library.json').read_text()),
    'review_files_sha256': {name: sha((out / name).read_bytes()) for name in review_files},
    'content_review': '13 authored representative samples; original local definitions and optional questions; independent literacy review pending',
    'storybook': 'Beginner follows the supplied illustrated-book reference; lamp story opens first with optional integrated meaning, previous/next navigation and header controls',
    'human_testing': 'Not yet recorded in this release',
    'microphone': 'Optional; requires explicit on-device browser availability; no remote fallback',
    'source_review_checks': json.loads(args.checks.read_text()) if args.checks else None,
    'source_review_boundary': 'Same-author source checks; real audible output, on-device processing and assistive technology require device review',
}
(out / 'release.json').write_text(json.dumps(release, indent=2) + '\n')
print(json.dumps({'output': 'projects/read-good/index.html', 'bytes': len(page.encode()), 'sha256': release['html_sha256']}))
