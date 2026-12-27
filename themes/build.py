"""Build a gallery from the committed profile, without touching the live README."""
from pathlib import Path
import re
from colorsys import rgb_to_hls, hls_to_rgb
import xml.etree.ElementTree as ET

themes = {
    # slug: title, widget theme, background, low, middle, accent, highlight, text
    'crimson': ('Crimson', 'satan', '10070b','38121e','941633','ff274e','ff91a0','fff4f6'),
    'glacier': ('Glacier', 'neon', '031219','0b3647','076c94','28d6ff','8eeaff','effcff'),
    'iris': ('Iris', 'github-dark', '0f0a1b','2d1d49','6134a4','ad79ff','ddbcff','faf6ff'),
    'jade': ('Jade', 'zen', '06130e','113929','14754c','39e69b','93f6c7','f0fff7'),
    'cobalt': ('Cobalt', 'github-dark', '070e20','122b5a','2053b8','508eff','a0caff','f4f8ff')
}
groups = [
    '000000 100b0a','372420 2b1c19 48271b 533021 69311f 55362a',
    '9b381b 6b2411 a14220','ff591f ff4500 ff672c',
    'ff9369 ffab73 ff9872 ff9266 ff8c53 ff7944 ff7847 ff8050',
    'fff7f3 fff0dc fff4ed'
]
def blend(a,b,t):
    return ''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (0,2,4))

source=Path('README.md').read_text()
assets=sorted(set(re.findall(r'\./assets/([\w-]+\.svg)',source)))
assert len(assets)>=15
root=Path('themes')
gallery=['# Choose a profile palette','Select a banner to open the full animated preview. [Current Universe profile](https://github.com/1ACEN)']
for slug,(title,widget,*palette) in themes.items():
    out=root/slug/'assets'
    out.mkdir(exist_ok=True,parents=True)
    bg,low,mid,accent,light,fg=palette
    colors={key:value for keys,value in zip(groups,palette) for key in keys.split()}
    colors.update({'ffdec8':blend(light,fg,.6),'dbc6be':blend(fg,low,.22),
                   'd54b1d':blend(mid,accent,.55),'a93a15':blend(mid,accent,.35),
                   'db5421':blend(mid,accent,.72),'ff9a58':light,'ff702d':accent,
                   'ff8050':blend(light,accent,.65),'ff7944':blend(light,accent,.65)})
    def recolor(match):
        key = match[1].lower()
        if key in ('000000','ffffff','ececec'):
            return '#' + key
        if key in colors:
            return '#' + colors[key]
        r,g,b=(int(key[j:j+2],16)/255 for j in (0,2,4))
        _,l,s=rgb_to_hls(r,g,b)
        if s < .1:
            return '#' + key
        hr,lg,bb=(int(accent[j:j+2],16)/255 for j in (0,2,4))
        h,_,_=rgb_to_hls(hr,lg,bb)
        rgb=hls_to_rgb(h,l,s)
        return '#'+''.join('%02x'%round(255*c) for c in rgb)
    for asset in assets:
        svg=(Path('assets')/asset).read_text()
        result=re.sub(r'#([a-f0-9]{6})\b',recolor,svg,flags=re.I)
        ET.fromstring(result)
        assert result.count('@keyframes')==svg.count('@keyframes')
        (out/asset).write_text(result)
    doc=re.sub(r'theme=[\w-]+','theme='+widget,source)
    doc=re.sub(r'\[([^\]]+)\]\(https://github.com/1ACEN/1ACEN/issues/new\?[^)]+\)',r'\1',doc)
    doc=re.sub(r'Select a move, then submit.*','[Play on the live profile](https://github.com/1ACEN#playground)',doc)
    (out.parent/'README.md').write_text(f'[← All palettes](../README.md) · **{title}** · Preview only\n\n'+doc)
    gallery.append(f'### [{title}]({slug}/README.md)\n\n[![{title} animated preview]({slug}/assets/identity.svg)]({slug}/README.md)')
gallery.append('The previews use a snapshot of the public activity and chess board. GitSkins cards use the closest available free presets and retain their own chart colors.')
(root/'README.md').write_text('\n\n'.join(gallery)+'\n')

