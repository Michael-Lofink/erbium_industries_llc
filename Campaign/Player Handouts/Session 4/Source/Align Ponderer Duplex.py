from pathlib import Path
from pypdf import PdfReader
import base64,json,shutil,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent.parent
out=root/'Cricut/Two-Sided/Print Files'
source=out/'Ponderer - Design Space Front.pdf'
if not source.exists():shutil.copyfile('/home/michaellofink/Downloads/PondererSession4WithBleed.pdf',source)
pdf=PdfReader(source);page=pdf.pages[0]
assert len(pdf.pages)==1 and list(page.mediabox)==[0,0,612,792]
# Geometry from this Design Space export's image placement matrix.
image=page.images[0].image
assert image.size==(1776,2366)
px_mm_x=568.640015*.75/1776*25.4/72
px_mm_y=757.599976*.75/2366*25.4/72
left_mm=49.919998*.75*25.4/72
top_mm=(807.519958-757.599976)*.75*25.4/72
# Midpoints of each card's solid-color bleed boundary in the embedded image.
# Bleed is symmetric, so these are also the trim centers.
centers_px=[(480,628),(1295.5,628),(480,1738),(1295.5,1738)]
ns='{http://www.w3.org/2000/svg}'
ET.register_namespace('', 'http://www.w3.org/2000/svg')
svg=ET.Element(ns+'svg',{'width':'215.9mm','height':'279.4mm','viewBox':'0 0 215.9 279.4'})
original=ET.parse(root/'Cricut/Two-Sided/Back Artwork/01 - Ponderer Telepath.svg').getroot()
groups=[]
for child in list(original):
 if child.tag==ns+'rect':groups.append([])
 groups[-1].append(child)
assert len(groups)==4
positions=[]
for i,(nodes,(px,py)) in enumerate(zip(groups,centers_px)):
 front_x=left_mm+px*px_mm_x;front_y=top_mm+py*px_mm_y
 assert 0 < front_x < 215.9 and 0 < front_y < 279.4
 back_x=215.9-front_x;back_y=front_y
 dest_x=back_x-34.5;dest_y=back_y-47
 old_x=float(nodes[0].attrib['x']);old_y=float(nodes[0].attrib['y'])
 g=ET.SubElement(svg,ns+'g',{'transform':f'translate({dest_x-old_x:.6f} {dest_y-old_y:.6f})'})
 for node in nodes:g.append(node)
 positions.append({'card':i+1,'front_center_mm':[front_x,front_y],'back_center_mm':[back_x,back_y],'front_trim_mm':[front_x-31.5,front_y-44,63,88],'back_bleed_mm':[dest_x,dest_y,69,94]})
art=ET.tostring(svg,encoding='unicode').replace('Arial,sans-serif','CardSans,Arial,sans-serif')
fonts=''
for suffix,weight in [('Regular',400),('Bold',700)]:
 data=base64.b64encode((root/f'Source/Assets/Fonts/LiberationSans-{suffix}.ttf').read_bytes()).decode()
 fonts+=f'@font-face{{font-family:CardSans;src:url(data:font/ttf;base64,{data}) format("truetype");font-weight:{weight}}}'
html=f'<!doctype html><meta charset="utf-8"><title>Ponderer matched backs</title><style>@page{{size:letter;margin:0}}html,body{{margin:0;width:215.9mm;height:279.4mm}}svg{{display:block;width:215.9mm;height:279.4mm}}{fonts}</style>'+art
(out/'Ponderer - Matched Back.html').write_text(html)
(out/'Ponderer - Alignment.json').write_text(json.dumps({'source':source.name,'status':'Digitally aligned; physical printer offset awaiting test','page_mm':[215.9,279.4],'duplex':'long-edge','bleed_mm':3,'measurement_tolerance_mm':0.15,'cards':positions},indent=2)+'\n')
print(json.dumps(positions,indent=2))
