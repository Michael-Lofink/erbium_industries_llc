import json, shutil, re
from pathlib import Path
from PIL import Image
root=Path('/home/michaellofink/Documents/Erbium Industries LLC')
out=root/'Campaign/Player Handouts/Session 4'
manifest=json.loads((out/'Source/PNG Manifest.json').read_text())
expanded=[]
for x in manifest:
 for folder in ['Individual Cards','Individual Backs']:
  p=out/'Cricut'/folder/x['file']; im=Image.open(p).convert('RGBA')
  assert im.size == (1512,2112), (p,im.size)
  im.save(p,dpi=(609.6,609.6))
 expanded += [x]*x['count']
names=['01 - Ponderer Telepath','02 - Reward Feats A','03 - Rewards and Couplers','04 - Grounding Wraps']
for i in range(4):
 sheet=Image.new('RGBA',(3096,4296),(0,0,0,0))
 for j,x in enumerate(expanded[4*i:4*i+4]):
  im=Image.open(out/'Cricut/Individual Cards'/x['file'])
  sheet.alpha_composite(im,((j%2)*1584,(j//2)*2184))
 sheet.save(out/'Cricut'/(names[i]+'.png'),dpi=(609.6,609.6))
svg='<svg xmlns="http://www.w3.org/2000/svg" width="63mm" height="88mm" viewBox="0 0 63 88"><rect x="0" y="0" width="63" height="88" rx="1.0583" fill="black"/></svg>\n'
(out/'Cricut/Blank Card Backing - 63x88mm.svg').write_text(svg)

(out/'Cricut/Back Sheets').mkdir(exist_ok=True)
for i in range(4):
 sheet=Image.new('RGBA',(3096,4296),(0,0,0,0))
 for j,x in enumerate(expanded[4*i:4*i+4]):
  im=Image.open(out/'Cricut/Individual Backs'/x['file'])
  sheet.alpha_composite(im,((j%2)*1584,(j//2)*2184))
 sheet.save(out/'Cricut/Back Sheets'/(names[i]+'.png'),dpi=(609.6,609.6))
print('Packaged four front sheets and four matching back sheets at 129 x 179 mm.')
