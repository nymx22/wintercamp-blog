"""Rebuild tuner.html after editing control-panel.css, voices.css or tuner.src.html."""
from pathlib import Path
d = Path(__file__).parent
voices = (d/'voices.css').read_text()
lines = voices.splitlines()
imports = [l for l in lines if l.startswith('@import')]
rest = '\n'.join(l for l in lines if not l.startswith('@import'))
css = '\n'.join(imports) + '\n' + (d/'control-panel.css').read_text() + '\n' + rest
# voices.css mentions </style> in a comment; harmless in Add CSS, but it would end a gadget's style block
css = css.replace('<style> … </style>', 'a style tag')
(d/'tuner.html').write_text((d/'tuner.src.html').read_text().replace('/*CSS*/', css))
