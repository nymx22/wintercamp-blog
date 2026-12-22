"""Collect the participant pages into docs/, the folder GitHub Pages serves as the website.
Run this after changing the handout, tuner or voices."""
import subprocess, sys
from pathlib import Path
root = Path(__file__).parent
site = root/'docs'
site.mkdir(exist_ok=True)
subprocess.run([sys.executable, root/'snippets/build-tuner.py'], check=True)
pages = {'handout.html':'handout/handout.html', 'tuner.html':'snippets/tuner.html',
         'effects.html':'snippets/effects.html',
         'voices.html':'snippets/voices-demo.html', 'voices.css':'snippets/voices.css'}
for name, src in pages.items():
    (site/name).write_text((root/src).read_text().replace('../snippets/', '').replace('voices-demo.html', 'voices.html'))
(site/'.nojekyll').write_text('')
(site/'index.html').write_text("""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Winter Camp Day 2: make a blog</title>
<style>
body{margin:0;background:#f4f1ea;color:#1a1a1a;font:20px/1.55 Georgia,serif}
main{max-width:620px;margin:auto;padding:56px 20px}
h1{font:700 2rem/1.2 "Courier New",monospace;margin:0 0 .4em}
ol{padding-left:1.3em}li{margin:1.3em 0}
a{color:#b30f4a;font:700 1.15em "Courier New",monospace}
</style></head><body><main>
<h1>Make a blog that looks like you</h1>
<p>Winter Camp, Day 2. Keep this page open.</p>
<ol>
<li><a href="handout.html">Handout</a><br>Every step, from signing up to changing how it looks.</li>
<li><a href="tuner.html">Blog tuner</a><br>Turn the knobs, copy the CSS, paste it into Blogger.</li>
<li><a href="effects.html">Effect box</a><br>Sparkles, stickers, a flashlight. Pick exactly 3.</li>
<li><a href="voices.html">Voices</a><br>Write your post here. Whisper, shout, cross out, hide.</li>
</ol></main></body></html>
""")
print('docs/ ready:', ', '.join(sorted(f.name for f in site.iterdir() if not f.name.startswith('._'))))
