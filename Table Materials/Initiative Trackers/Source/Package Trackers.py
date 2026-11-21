from pathlib import Path
import json, re, zipfile
import xml.etree.ElementTree as ET
from PIL import Image
from pypdf import PdfReader

out=Path(__file__).resolve().parent.parent
manifest=json.loads((out/'Source/Tracker Manifest.json').read_text())
height=round(manifest['dimensions_inches']['total']*600)
preview=Image.new('RGB',(1200,474),'#f6f4ee')
for folder,width in [('Individual',1800),('Print Then Cut',3750)]:
 expected_height=height if folder=='Individual' else round(manifest['sheets'][0]['size_inches'][1]*600)
 for i,f in enumerate(sorted((out/folder).glob('*.png'))):
  with Image.open(f) as source:
   im=source.convert('RGBA')
  assert im.size==(width,expected_height),(f,im.size)
  assert im.getchannel('A').crop((40,40,1760,height-40)).getextrema()==(255,255),f
  if folder=='Print Then Cut':
   assert im.getchannel('A').crop((1802,0,1948,expected_height)).getextrema()==(0,0),f
   assert im.getchannel('A').crop((0,height+2,width,height+148)).getextrema()==(0,0),f
   for x in [0,1950]:
    for y in [0,round((100/25.4+.25)*600)]:
     assert im.getchannel('A').crop((x+40,y+40,x+1760,y+height-40)).getextrema()==(255,255),f
  im.save(f,dpi=(600,600))
  if folder=='Individual':
   face=im.crop((0,round(height*.6),width,height)).resize((300,158),Image.Resampling.LANCZOS)
   preview.paste(face,((i%4)*300,(i//4)*158),face)
preview.save(out/'Tracker Preview.png')
ns={'s':'http://www.w3.org/2000/svg'}
for name,width,count,mm_height in [('Four Trackers - Score',625,8,206.35),('Two Trackers - Score',625,4,100),('One Tracker - Score',300,2,100)]:
 root=ET.parse(out/'Score Overlays'/(name+'.svg')).getroot()
 assert abs(float(root.attrib['height'][:-2])-mm_height)<.0001
 box=root.find('s:g/s:rect',ns)
 assert float(box.attrib['width'])==width
 assert abs(float(box.attrib['height'])*.254-mm_height)<.0001
 assert len(root.findall('s:g',ns))==2
 lines=root.find('.//s:path',ns).attrib['d']
 segments=re.findall(r'M([\d.]+) ([\d.]+)H([\d.]+)',lines)
 assert len(segments)==count
 for x,y,end in segments:
  assert min(abs(float(y)*.254-v) for v in ([40,60,146.35,166.35] if count==8 else [40,60]))<.0001
  assert float(end)-float(x)==300
pdf=PdfReader(out/'Initiative Trackers - Letter.pdf')
assert len(pdf.pages)==3
for page in pdf.pages:
 assert abs(float(page.mediabox.width)-612)<.01
 assert abs(float(page.mediabox.height)-792)<.01
 assert '4 cm faces / 2 cm top' in page.extract_text()
with zipfile.ZipFile(out/'Initiative Trackers - Cricut Kit.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted((out/'Print Then Cut').glob('*.png')):
  z.write(f,str(f.relative_to(out)))
 for rel in ['Score Overlays/Four Trackers - Score.svg','Score Overlays/One Tracker - Score.svg','START HERE.txt','Tracker Preview.png','Initiative Trackers - Letter.pdf']:
  z.write(out/rel,rel)
with zipfile.ZipFile(out/'Initiative Trackers - Cricut Kit.zip') as z:
 assert z.testzip() is None
 for name in z.namelist():
  assert z.read(name)==(out/name).read_bytes()
print('Verified 15 PNGs, three score overlays, three Letter PDF pages, and the refreshed ZIP.')
