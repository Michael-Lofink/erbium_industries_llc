const fs=require('fs'),path=require('path'),{chromium}=require('playwright'),{execFileSync}=require('child_process');
(async()=>{
 const out=path.resolve(__dirname,'..'),manifest=JSON.parse(fs.readFileSync(path.join(__dirname,'Tracker Manifest.json')));
 const height=manifest.dimensions_inches.total*100;
 const temp=fs.mkdtempSync('/tmp/initiative-prints-'),pdfs=[];
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:625,height:Math.ceil(height)},deviceScaleFactor:1});
 for(const group of ['individuals','sheets'])for(const entry of manifest[group]){
  const single=group==='individuals',dir=single?'Individual':'Artwork SVG',w=single?300:625;
  const svg=fs.readFileSync(path.join(out,dir,entry.file+'.svg'),'utf8');
  const rasterHeight=Math.round(entry.size_inches[1]*600);
  await page.setViewportSize({width:w*6,height:rasterHeight});
  await page.setContent('<!doctype html><style>html,body{margin:0;background:transparent}svg{display:block;width:'+(w*6)+'px;height:'+rasterHeight+'px}</style>'+svg);await page.evaluate(()=>document.fonts.ready);
  const overflow=await page.locator('.face-name,.top-name').evaluateAll(es=>es.map(e=>({text:e.textContent,x:e.getBBox().x,right:e.getBBox().x+e.getBBox().width})).filter(e=>e.x<12||e.right>288));
  if(overflow.length)throw Error(JSON.stringify(overflow));
  await page.screenshot({path:path.join(out,single?'Individual':'Print Then Cut',entry.file+'.png'),omitBackground:true});
  if(!single){
   const html='<!doctype html><meta charset="utf-8"><style>@page{size:letter;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#243748}header{position:absolute;left:1.125in;top:.45in;width:6.25in}h1{font-size:14px;margin:0 0 7px}p{font-size:11px;margin:5px 0}.art{position:absolute;left:1.125in;top:1.2in;width:6.25in;height:206.35mm}.art svg{display:block;width:6.25in;height:206.35mm}footer{position:absolute;left:1.125in;top:9.6in;width:6.25in}</style><header><h1>'+entry.characters.join(' / ')+'</h1><p>Initiative trackers • 4 cm faces / 2 cm top / 3-inch width</p></header><div class="art">'+svg+'</div><footer><p><b>Hand cutting:</b> print single-sided at Actual Size / 100%. Cut the four outer shapes.</p><p>Score each strip 4 and 6 cm from its top; fold both faces down with the print outside.</p><p><b>Cricut:</b> use the separate PNG and score overlay in Design Space to add sensor marks.</p></footer>';
   const f=path.join(temp,entry.file+'.pdf');await page.setContent(html);await page.evaluate(()=>document.fonts.ready);await page.pdf({path:f,preferCSSPageSize:true,printBackground:true});pdfs.push(f);
  }
 }
 await browser.close();execFileSync('python',['-c','from pypdf import PdfWriter; import sys; w=PdfWriter(); [w.append(p) for p in sys.argv[2:]];w.write(sys.argv[1])',path.join(out,'Initiative Trackers - Letter.pdf'),...pdfs]);
 fs.rmSync(temp,{recursive:true});console.log('Rendered 12 individual PNGs, three four-tracker PNGs, and three-page Letter PDF. All name bounds checked.');
})();
