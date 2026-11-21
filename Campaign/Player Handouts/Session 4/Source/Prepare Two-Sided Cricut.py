from pathlib import Path
from PIL import Image
import json,base64,html,textwrap
root=Path(__file__).resolve().parent.parent
out=root/'Cricut/Two-Sided'
for folder in ['Front Sheets','Back Artwork']:(out/folder).mkdir(parents=True,exist_ok=True)
cards=json.loads((root/'Session 4 Cards.json').read_text())
manifest=json.loads((root/'Source/PNG Manifest.json').read_text())
bytitle={c['title']:c for c in cards}
expanded=[c for c in manifest for _ in range(c['count'])]
names=['01 - Ponderer Telepath','02 - Reward Feats','03 - Rewards and Couplers','04 - Grounding Wraps']
layouts=[]
for sheet in range(4):
 entries=expanded[sheet*4:sheet*4+4]
 front=Image.new('RGBA',(3168,4368),(0,0,0,0))
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="138mm" height="188mm" viewBox="0 0 138 188">']
 positions=[]
 for j,entry in enumerate(entries):
  col,row=j%2,j//2
  im=Image.open(root/'Cricut/Individual Cards'/entry['file']).convert('RGBA')
  assert im.size==(1512,2112)
  front.alpha_composite(im,(col*1656,row*2256))
  c=bytitle[entry['title']]
  # Mirror the card positions for long-edge duplex; keep each back's text upright.
  bx=(1-col)*69;by=row*94;cx=bx+34.5
  icon=(root/'Source/Assets'/(c['icon_back']+'.svg')).read_bytes()
  uri='data:image/svg+xml;base64,'+base64.b64encode(icon).decode()
  svg.append(f'<rect x="{bx}" y="{by}" width="69" height="94" fill="{c["color_back"]}"/>')
  svg.append(f'<text x="{cx}" y="{by+22}" fill="white" font-family="Arial,sans-serif" font-size="3.2" text-anchor="middle">{html.escape(c["reward_category"])}</text>')
  svg.append(f'<image x="{cx-14}" y="{by+29}" width="28" height="28" href="{uri}"/>')
  lines=textwrap.wrap(c['title'],width=22)
  for k,line in enumerate(lines):svg.append(f'<text x="{cx}" y="{by+68+k*5}" fill="white" font-family="Arial,sans-serif" font-size="4" font-weight="bold" text-anchor="middle">{html.escape(line)}</text>')
  positions.append(dict(title=c['title'],front_trim_mm=[col*69,row*94,63,88],back_trim_in_artwork_mm=[bx+3,by+3,63,88]))
 svg.append('</svg>')
 front.save(out/'Front Sheets'/(names[sheet]+'.png'),dpi=(609.6,609.6))
 (out/'Back Artwork'/(names[sheet]+'.svg')).write_text('\n'.join(svg))
 layouts.append(dict(sheet=names[sheet],front_size_mm=[132,182],back_artwork_size_mm=[138,188],cards=positions))
(out/'Alignment Layout.json').write_text(json.dumps(dict(status='Awaiting actual Design Space front print PDF for Letter-page placement.',duplex='long-edge',back_bleed_mm=3,fronts_unchanged=True,back_artwork_origin='For a portrait page of width W and front image origin (x,y), place back artwork at (W-x-132-3, y-3) mm. Verify actual front size is 132 x 182 mm first.',sheets=layouts),indent=2)+'\n')
print('Prepared four 132 x 182 mm front uploads and matching back artwork with 3 mm bleed. Final Letter alignment awaits Design Space PDF.')
