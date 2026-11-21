from pathlib import Path
import base64,html,json,shutil
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent.parent
ASSETS=OUT/'Source/Assets'
for d in ['Artwork SVG','Print Then Cut','Individual','Score Overlays']: (OUT/d).mkdir(exist_ok=True)
fontdir=ROOT/'Campaign/Player Handouts/Session 4/Source/Assets/Fonts'
for name in ['LiberationSans-Regular.ttf','LiberationSans-Bold.ttf']:
 shutil.copyfile(fontdir/name,ASSETS/name)
def uri(p):
 p=Path(p);mime='image/png' if p.suffix=='.png' else 'image/webp'
 return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
fonts=''
for weight,name in [(400,'LiberationSans-Regular.ttf'),(700,'LiberationSans-Bold.ttf')]:
 fonts+='@font-face{font-family:Tracker;src:url(data:font/ttf;base64,'+base64.b64encode((ASSETS/name).read_bytes()).decode()+') format("truetype");font-weight:'+str(weight)+';}'
characters=[
 dict(name='Tarn',label=['TARN'],group='FED 7000 142',role='CUSTOM RIG / FIELD MECHANIC',color='#f6a5bf',accent='#e2c06b',bg='#231c32',motif='stars',icon='headphones',image=str(ROOT/'Resources/Art/Characters/characterPortrait_Tarn.png'),mini='59137544'),
 dict(name='8-Ball',label=['8-BALL'],group='FED 7000 142',role='ANDROID / SIDEARMS',color='#85cfed',accent='#d9bb75',bg='#142433',motif='target',icon='eight',image=str(ROOT/'Resources/Art/Characters/characterPortrait_8Ball.png'),mini='59456598'),
 dict(name='Ponderer',label=['PONDERER'],group='FED 7000 142',role='OF OCEANUS',color='#e59bed',accent='#59dbd9',bg='#271b3b',motif='bubbles',icon='mind',image=str(ROOT/'Resources/Art/Characters/characterPortrait_Ponderer.png'),mini='59275069'),
 dict(name='Mordrun',label=['MORDRUN'],group='FED 7000 142',role='STRONGLIMB',color='#72d5bc',accent='#f0a1d7',bg='#162d2a',motif='sound',icon='mic',image=str(ROOT/'Resources/Art/Characters/characterPortrait_Mordrun.png'),mini='59102382'),
 dict(name='Electrovore',label=['ELECTROVORE'],group='THE LAST GRIN',role='ELECTRICAL DISCHARGE',color='#8fe9ff',accent='#e9be72',bg='#132b3b',motif='lightning',icon='bolt',image=str(ROOT/'Resources/Art/Creatures/creaturePortrait_Electrovore.webp')),
 dict(name='A. Sop',label=['A. SOP'],group='FRESH-BREATH',role='SETTLEMENT LEADER',color='#dac089',accent='#b9c9ca',bg='#2e2922',motif='panels',icon='habitat'),
 dict(name='Nera Sop',label=['NERA SOP'],group='FRESH-BREATH',role='CLINIC',color='#90e0d1',accent='#efc4ab',bg='#16322e',motif='pulse',icon='medical'),
 dict(name='Chief',label=['CHIEF'],group='FED 7000 142',role='PILOT',color='#b7b0ed',accent='#d5c284',bg='#25283d',motif='target',icon='pilot'),
 dict(name='PPPPP',label=['PPPPP'],group='FRESH-BREATH',role='ELECTROVORE HUNTER',color='#ddb778',accent='#8fc5c9',bg='#2e2820',motif='target',icon='hunter'),
 dict(name='Baron Bon Bortish',label=['BARON BON','BORTISH'],group='FRESH-BREATH',role='SCAVENGER',color='#c9b78e',accent='#91c6bb',bg='#292a23',motif='panels',icon='salvage'),
 dict(name='Mara Venn',label=['MARA VENN'],group='FRESH-BREATH',role='GALLEY',color='#f0b88c',accent='#d7cfac',bg='#3b2820',motif='panels',icon='pot'),
 dict(name='Oren Dask',label=['OREN DASK'],group='FRESH-BREATH',role='MAINTENANCE',color='#a8c4d0',accent='#e2bc75',bg='#213039',motif='panels',icon='wrench')]
# Public names and roles only. Mordrun's concealed identity stays out of the print files.
icons={
'headphones':'<path d="M-35 9V-6a35 35 0 0 1 70 0V9M-34 5h-11v33h18V5zM34 5h11v33H27V5z"/><path d="M-13-33l13 8 13-8M-5 18h10M0 12v12"/>',
'eight':'<circle r="42"/><circle r="30"/><text x="0" y="18" text-anchor="middle" font-size="51" font-weight="700" stroke="none" fill="currentColor">8</text>',
'mind':'<circle cy="-6" r="25"/><ellipse cx="-9" cy="-9" rx="5" ry="9"/><ellipse cx="9" cy="-9" rx="5" ry="9"/><path d="M-43-25q-16 25 0 50M43-25q16 25 0 50M-29 35q29 17 58 0"/>',
'mic':'<g transform="rotate(32)"><rect x="-19" y="-49" width="38" height="45" rx="19"/><path d="M-12-3h24v42h-24zM-16-34h32M-19-24h38M-18-14h36M0 40v12"/></g>',
'bolt':'<path d="M8-53l-40 60h27l-9 46L36-12H8z"/>',
'habitat':'<path d="M-48 35h96V-8L27-37h-54L-48-8zM-48-8h96M-16 35V6h32v29M-31-23h11M20-23h11"/><path d="M-56 44h112M-9-47h18"/>',
'medical':'<path d="M-16-45h32v29h29v32H16v29h-32V16h-29v-32h29z"/><path d="M-60 0h11M49 0h11"/>',
'pilot':'<path d="M0-43L13-7 50 17 50 29 11 14 11 39 25 49 -25 49 -11 39 -11 14 -50 29 -50 17 -13-7z"/>',
'hunter':'<circle r="39"/><circle r="14"/><path d="M0-57v30M0 27v30M-57 0h30M27 0h30"/>',
'salvage':'<path d="M-42-20L0-42 42-20 42 28 0 49 -42 28zM-42-20L0 3 42-20M0 3v46M-21-31L21-8M-25 11v17M-34 16l18 9"/>',
'pot':'<path d="M-40-2h80v25q0 21-22 21h-36q-22 0-22-21zM-48-4h96M-14-15h28M-40 10h-12v16h14M40 10h12v16H38M-22-27q-14-12 0-24M0-27q-14-12 0-24M22-27q-14-12 0-24"/>',
'wrench':'<path d="M-30-42q-27 22-5 43l36 35q20 19 34 4 15-15-3-33L-4-29q-6-18-25-20l11 20-17 10-12-18M20 22l10 10"/>'}
def emblem(c,x,y,scale=1):
 return f'<g transform="translate({x} {y}) scale({scale})" stroke="{c["color"]}" color="{c["color"]}" fill="none" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round">{icons[c["icon"]]}</g>'
def motif(c,y=0,h=300):
 color=c['accent'];parts=[]
 if c['motif']=='stars':
  for x,yy in [(28,65),(272,100),(38,192),(258,185),(61,30)]:parts.append(f'<path d="M{x-5} {yy}h10M{x} {yy-5}v10"/>')
 elif c['motif']=='sound':
  for i in range(12):
   height=[7,15,28,17,10,22][i%6];parts.append(f'<path d="M{20+i*24} 285v-{height}"/>')
 elif c['motif']=='lightning':parts.append('<path d="M20 40l15 48-19 9 18 50-12 19 20 38M280 40l-15 48 19 9-18 50 12 19-20 38"/>')
 elif c['motif']=='bubbles':
  for x,yy,r in [(29,80,9),(272,114,12),(24,180,6),(275,200,5)]:parts.append(f'<circle cx="{x}" cy="{yy}" r="{r}"/>')
 elif c['motif']=='pulse':parts.append('<path d="M20 183h30l10-20 14 39 15-61 17 42h174"/>')
 else:parts.append('<path d="M18 70h10v45h-10M282 70h-10v45h10M18 175h10v35h-10M282 175h-10v35h10"/>')
 return '<g fill="none" stroke="'+color+'" stroke-width="1.3" opacity=".4">'+''.join(parts)+'</g>'
def name_text(c,y,size=35,cls='face-name'):
 lab=c['label'];size=min(size,250/(max(map(len,lab))*.76))
 return ''.join(f'<text class="{cls}" x="150" y="{y+(i-(len(lab)-1)/2)*31}" text-anchor="middle" fill="#fff9ee" font-size="{size:.2f}" font-weight="700" letter-spacing="1">{html.escape(line)}</text>' for i,line in enumerate(lab))
def panel(c,key):
 b=c['bg'];co=c['color'];ac=c['accent']
 s=f'<rect width="300" height="300" fill="{b}"/><path d="M14 32V15h33M253 15h33v17M14 267v18h33M253 285h33v-18" fill="none" stroke="{co}" stroke-width="2"/>'
 s+=f'<text x="150" y="27" text-anchor="middle" fill="{co}" font-size="8.5" letter-spacing="2">{c["group"]}</text>'+motif(c)
 if c.get('image'):
  clip=f'portrait-{key}'
  s+=f'<defs><clipPath id="{clip}"><path d="M59 44H241L259 62V204H41V62Z"/></clipPath></defs>'
  s+=f'<path d="M59 44H241L259 62V204H41V62Z" fill="#10151d" stroke="{co}" stroke-width="1"/>'
  if c.get('crop'):
   s+=f'<g clip-path="url(#{clip})"><svg x="41" y="44" width="218" height="160" viewBox="{c["crop"]}" preserveAspectRatio="xMidYMin slice"><image width="2078" height="2078" href="{uri(c["image"])}"/></svg></g>'
  else:s+=f'<image x="41" y="44" width="218" height="160" href="{uri(c["image"])}" preserveAspectRatio="xMidYMid {"meet" if c["name"]=="Electrovore" else "slice"}" clip-path="url(#{clip})"/>'
  s+=f'<path d="M41 204H259" stroke="{co}" stroke-width="2"/>'
 else:
  s+=f'<circle cx="150" cy="126" r="77" fill="#101a20" stroke="{co}" stroke-width="1"/><circle cx="150" cy="126" r="68" fill="none" stroke="{ac}" stroke-width=".8" stroke-dasharray="2 7"/>'
  s+=emblem(c,150,126,1.05)
  s+=f'<path d="M75 208h150" stroke="{ac}" stroke-width="1"/>'
 s+=name_text(c,250,36)
 s+=f'<rect x="45" y="267" width="210" height="16" fill="{b}"/><text x="150" y="278" text-anchor="middle" fill="{co}" font-size="8" letter-spacing="1.2">{c["role"]}</text>'
 return s
def tracker(c,i):
 clip='strip'+str(i)
 s=f'<defs><clipPath id="{clip}"><rect width="300" height="800" rx="8"/></clipPath></defs><g clip-path="url(#{clip})">'
 s+=f'<rect width="300" height="800" fill="{c["bg"]}"/>'
 s+='<g transform="translate(300 300) rotate(180)">'+panel(c,str(i)+'gm')+'</g>'
 s+='<g transform="translate(0 500)">'+panel(c,str(i)+'players')+'</g>'
 # The top panel reads toward the GM at the upper end of the unfolded strip.
 s+='<g transform="translate(300 500) rotate(180)">'
 s+=f'<rect x="10" y="10" width="280" height="180" rx="7" fill="#101a20" stroke="{c["color"]}" stroke-width="1"/>'
 s+=f'<path d="M22 24h55M223 24h55M22 176h55M223 176h55" stroke="{c["accent"]}" stroke-width="2"/>'
 s+=emblem(c,150,55,.45)+name_text(c,116,30,'top-name')
 s+=f'<text x="150" y="163" text-anchor="middle" fill="{c["color"]}" font-size="8" letter-spacing="1.6">{c["group"]}</text></g>'
 for yy in [300,500]:s+=f'<path d="M0 {yy}h8M292 {yy}h8" stroke="{c["color"]}" stroke-width="1.4"/>'
 return s+'</g>'
def wrap(body,width,height):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width/100}in" height="{height/100}in" viewBox="0 0 {width} {height}"><style>{fonts}text{{font-family:Tracker,Arial,sans-serif}}</style>{body}</svg>'
manifest=[]
for i,c in enumerate(characters):
 name=f'{i+1:02d} - {c["name"]}'
 (OUT/'Individual'/(name+'.svg')).write_text(wrap(tracker(c,i),300,800))
 manifest.append(dict(file=name,name=c['name'],size_inches=[3,8],score_inches=[3,5]))
sheets=[]
for i in range(6):
 a,b=characters[i*2:i*2+2];name=f'{i+1:02d} - {a["name"]} and {b["name"]}'
 body=tracker(a,i*2)+f'<g transform="translate(325 0)">'+tracker(b,i*2+1)+'</g>'
 (OUT/'Artwork SVG'/(name+'.svg')).write_text(wrap(body,625,800))
 sheets.append(dict(file=name,characters=[a['name'],b['name']],size_inches=[6.25,8]))
for name,width,lines in [('Two Trackers - Score',625,'M0 300H300M325 300H625M0 500H300M325 500H625'),('One Tracker - Score',300,'M0 300H300M0 500H300')]:
 (OUT/'Score Overlays'/(name+'.svg')).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{width/100}in" height="8in" viewBox="0 0 {width} 800">
<title>{name} with alignment box</title>
<desc>Size the entire overlay to {width/100} by 8 inches. Center the grouped overlay with the artwork. Ungroup and hide the magenta alignment box. Set the black lines to Score and attach them to the Print Then Cut artwork.</desc>
<g id="Alignment-Box-HIDE-BEFORE-MAKE" inkscape:label="Alignment Box - HIDE BEFORE MAKE"><rect x="0" y="0" width="{width}" height="800" fill="#ff00ff"/></g>
<g id="Fold-Lines-SET-TO-SCORE" inkscape:label="Fold Lines - SET TO SCORE"><path d="{lines}" fill="none" stroke="#000000" stroke-width="0.1"/></g>
</svg>''')
(OUT/'Source/Tracker Manifest.json').write_text(json.dumps(dict(dimensions_inches=dict(width=3,face=3,bridge=2,total=8),sheets=sheets,individuals=manifest,characters=characters),indent=2)+'\n')
print('Created 12 personalized trackers, six paired sheets, and two score overlays.')
