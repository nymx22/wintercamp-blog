"""Rebuild tuner.html and effects.html after editing control-panel.css, voices.css or a .src.html file."""
from pathlib import Path
d = Path(__file__).parent
voices = (d/'voices.css').read_text()
css = (d/'control-panel.css').read_text() + '\n' + voices
# voices.css mentions </style> in a comment; harmless in Add CSS, but it would end a gadget's style block
css = css.replace('<style> … </style>', 'a style tag')
for name in ('tuner', 'effects'):
    (d/f'{name}.html').write_text((d/f'{name}.src.html').read_text().replace('/*CSS*/', css))
