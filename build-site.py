"""Collect the participant pages into docs/, the folder GitHub Pages serves as the website.
Run this after changing the handout, tuner or voices."""
import subprocess, sys
from pathlib import Path
root = Path(__file__).parent
site = root/'docs'
site.mkdir(exist_ok=True)
subprocess.run([sys.executable, root/'snippets/build-tuner.py'], check=True)
pages = {'handout.html':'handout/handout.html', 'browse.html':'handout/browse.html', 'tuner.html':'snippets/tuner.html',
         'effects.html':'snippets/effects.html',
         'voices.html':'snippets/voices-demo.html', 'voices.css':'snippets/voices.css',
         'site.css':'snippets/site.css'}
for name, src in pages.items():
    text = (root/src).read_text().replace('../snippets/', '').replace('voices-demo.html', 'voices.html')
    if name.endswith('.html'):  # link back to the front page, only on the website
        text = text.replace('<h1>', '<a class="home" href="index.html">\u2190 All pages</a>\n<h1>', 1)
    (site/name).write_text(text)
(site/'.nojekyll').write_text('')
(site/'index.html').write_text("""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Winter Camp Day 2: make a blog</title>
<link rel="stylesheet" href="site.css">
<style>
main{max-width:860px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:30px;margin-top:26px}
.window{display:block;color:inherit;text-decoration:none}
.window:nth-child(2){--bar:var(--lav)}.window:nth-child(3){--bar:var(--sky)}
.window div{padding:14px 20px 20px}
.window b{display:block;font:italic 500 40px/1.1 var(--serif)}
.window:hover b,.window:focus-visible b{color:var(--ui)}
</style></head><body><main>
<h1>Make a blog that looks like you</h1>
<p>Winter Camp, Day 2. Keep this page open.</p>
<div class="grid">
<a class="window" href="handout.html"><div><b>1 · Handout</b>Every step, from signing up to following each other.</div></a>
<a class="window" href="tuner.html"><div><b>2 · Blog tuner</b>Turn the knobs, copy the CSS, paste it into Blogger.</div></a>
<a class="window" href="effects.html"><div><b>3 · Effect box</b>Sparkles, stickers, a flashlight. Pick exactly 3.</div></a>
<a class="window" href="voices.html"><div><b>4 · Voices</b>Whisper, shout, cross out, hide. Then copy it to your blog.</div></a>
<a class="window" href="browse.html"><div><b>5 · Look around</b>Blogs and homepages that look like someone. Find something to steal.</div></a>
<a class="window" href="https://docs.google.com/spreadsheets/d/18HFrLgMCpBOVaJ9l6B_2zhLby0aUm0V75kKz1hO2u48/edit" target="_blank" rel="noopener"><div><b>6 · Our blogs</b>The shared sheet. Add your blog, find everyone else's. A nickname is fine.</div></a>
</div></main></body></html>
""")
print('docs/ ready:', ', '.join(sorted(f.name for f in site.iterdir() if not f.name.startswith('._'))))
