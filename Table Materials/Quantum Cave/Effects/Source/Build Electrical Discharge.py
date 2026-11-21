from pathlib import Path
import math, random
out=Path(__file__).resolve().parent.parent
outer='M100 0H400V100H500V400H400V500H100V400H0V100H100Z'
hole='M200 200V300H300V200Z'
shape=outer+' '+hole
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="127mm" height="127mm" viewBox="0 0 500 500">',f'''<defs>
<clipPath id="area"><path d="{shape}" clip-rule="evenodd"/></clipPath>
<radialGradient id="field"><stop stop-color="#397884"/><stop offset=".48" stop-color="#143e56"/><stop offset="1" stop-color="#071723"/></radialGradient>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
</defs><g clip-path="url(#area)"><rect width="500" height="500" fill="url(#field)"/>''']
# Deterministic branching arcs. All decoration stays inside the measured area.
rng=random.Random(41)
for i in range(16):
 angle=2*math.pi*i/16+.07
 points=[]
 for r in [64,90,112,139,162,184,207,240,278]:
  offset=rng.uniform(-.115,.115) if r>64 else 0
  points.append((250+math.cos(angle+offset)*r,250+math.sin(angle+offset)*r))
 d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in points)
 svg += [f'<path d="{d}" fill="none" stroke="#33d9ff" stroke-width="10" opacity=".65" filter="url(#glow)"/>',f'<path d="{d}" fill="none" stroke="#76eaff" stroke-width="2.5"/>',f'<path d="{d}" fill="none" stroke="#edffff" stroke-width=".85"/>']
 x,y=points[4];a=angle+.46
 bd=f'M{x:.2f} {y:.2f} l{math.cos(a)*25:.2f} {math.sin(a)*25:.2f} l{math.cos(a-.7)*26:.2f} {math.sin(a-.7)*26:.2f} l{math.cos(a)*21:.2f} {math.sin(a)*21:.2f}'
 svg.append(f'<path d="{bd}" fill="none" stroke="#99efff" stroke-width="1.2"/>')
for p in range(100,500,100):
 svg.append(f'<path d="M{p} 0V500M0 {p}H500" stroke="#afe9ef" stroke-width=".8" opacity=".5"/>')
svg += [f'<path d="{outer}" fill="none" stroke="#91eaff" stroke-width="5"/>', '<rect x="201.5" y="201.5" width="97" height="97" fill="none" stroke="#ffdc80" stroke-width="3"/>',
'<rect x="139" y="12" width="222" height="35" rx="5" fill="#071723" opacity=".93"/>',
'<text x="250" y="27" text-anchor="middle" fill="#ffffff" font-family="Arial,sans-serif" font-weight="bold" font-size="10" letter-spacing="1.2">ELECTRICAL DISCHARGE</text>',
'<text x="250" y="40" text-anchor="middle" fill="#b9e9f2" font-family="Arial,sans-serif" font-size="8">ELECTROVORE</text>',
'<rect x="162" y="455" width="176" height="31" rx="5" fill="#071723" opacity=".93"/>',
'<text x="250" y="468" text-anchor="middle" fill="#ffdf89" font-family="Arial,sans-serif" font-weight="bold" font-size="10">10 FT EMANATION</text>',
'<text x="250" y="480" text-anchor="middle" fill="#b9e9f2" font-family="Arial,sans-serif" font-size="8">1 inch = 5 feet</text>', '</g></svg>']
art='\n'.join(svg)
(out/'Electrical Discharge - Artwork.svg').write_text(art)
(out/'Electrical Discharge - Basic Cut.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="127mm" height="127mm" viewBox="0 0 500 500"><path d="{shape}" fill="black" fill-rule="evenodd"/></svg>')
html='''<!doctype html><meta charset="utf-8"><title>Electrovore Electrical Discharge</title><style>
@page{size:letter;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#152c3d}main{width:8.5in;height:11in;padding:.6in .65in}h1{font-size:23px;margin:0 0 7px}p{font-size:13px;line-height:1.5;margin:8px 0}.sub{color:#455f6e}.art{width:5in;height:5in;margin:.4in auto .35in}.art svg{display:block;width:5in;height:5in}.note{border-top:1px solid #8aa8b6;padding-top:15px}.check{width:1in;height:1in;border:1px solid #152c3d;display:flex;align-items:center;justify-content:center;font-size:12px;margin-top:20px}
</style><main><h1>Electrical Discharge</h1><p class="sub">Electrovore • 10-foot emanation • Small or Medium source</p><div class="art">'''+art+'''</div><div class="note"><p><b>Print at Actual Size / 100% on Letter cardstock.</b> Each grid square is 1 inch. The complete shape measures 5 × 5 inches.</p><p>Cut the stepped outer edge and the central square. Lift the pawn, align the opening with its occupied square, then replace the pawn. Apply the emanation to the surrounding marked squares, subject to line of effect.</p><p>For Cricut Print Then Cut, upload the separate PNG at 5 × 5 inches and print through Design Space to add its sensor marks.</p><div class="check">1-inch check</div></div></main>'''
(out/'Electrical Discharge - Letter.html').write_text(html)
print('Created exact-scale vector artwork and print layout.')
