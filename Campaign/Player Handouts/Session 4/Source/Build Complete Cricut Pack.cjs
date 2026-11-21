const fs=require('fs'),path=require('path'),{chromium}=require('playwright'),{execFileSync}=require('child_process');
(async()=>{
 const root=path.resolve(__dirname,'..'),out=path.join(root,'Cricut/Ready to Print');fs.mkdirSync(out,{recursive:true});
 const temp=fs.mkdtempSync('/tmp/erbium-complete-cards-');
 const geometry=JSON.parse(fs.readFileSync(path.join(root,'Cricut/Two-Sided/Print Files/Ponderer - Alignment.json'))).cards;
 const defs=JSON.parse(fs.readFileSync(path.join(root,'Session 4 Cards.json')));
 const expanded=defs.flatMap(c=>Array(c.count).fill(c));
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});const page=await browser.newPage();
 await page.goto('file://'+path.join(root,'Session 4 Cards.html'));
 const styles=await page.locator('head').innerHTML();
 const fronts=await page.locator('.card').evaluateAll(es=>es.map(e=>e.outerHTML));
 if(fronts.length!==15)throw Error('Expected 15 fronts');
 await page.goto('file://'+path.join(root,'Session 4 Cards - Duplex.html'));
 const backPairs=await page.locator('.back').evaluateAll(es=>es.map(e=>[e.querySelector('.back-name').textContent,e.outerHTML]));
 const backs=Object.fromEntries(backPairs);
 const blank='<div class="card blank-spare" style="background:#563a69;width:63mm;height:88mm;border-radius:1.0583mm;padding:2mm"><div style="background:white;border-radius:1mm;width:100%;height:100%"></div></div>';
 const blankBack='<div class="card back" style="background:#563a69"><div class="back-frame"></div></div>';
 const override='<style>html,body{margin:0;padding:0;width:215.9mm;height:279.4mm;background:transparent}.positioned{position:absolute;width:63mm;height:88mm}.positioned>.card{margin:0!important;width:63mm!important;height:88mm!important}.bleed{position:absolute}.cover{position:absolute;background:white;left:18mm;top:18mm;width:142mm;height:192mm}@page{size:letter;margin:0}</style>';
 const records=[];
 for(let s=0;s<4;s++)for(const side of ['front','back']){
  let body=side==='front'?'<div class="cover"></div>':'';
  const cards=[];
  for(let slot=0;slot<4;slot++){
   const index=s*4+slot,c=expanded[index],g=geometry[slot];
   const [cx,cy]=side==='front'?g.front_center_mm:g.back_center_mm;
   const color=c?(side==='front'?c.color_front:c.color_back):'#563a69';
   // Extend only the background; the original card layout and inset frame retain their scale.
   const bleed=side==='front'?0.8:3;
   const card=side==='front'?(fronts[index]||blank):(c?backs[c.title]:blankBack);
   if(!card)throw Error('Missing card '+index);
   body+=`<div class="bleed" style="left:${cx-31.5-bleed}mm;top:${cy-44-bleed}mm;width:${63+bleed*2}mm;height:${88+bleed*2}mm;background:${color};border-radius:${side==='front'?1.8:0}mm"></div>`;
   body+=`<div class="positioned" style="left:${cx-31.5}mm;top:${cy-44}mm">${card}</div>`;
   cards.push({title:c?c.title:'Blank spare',center_mm:[cx,cy]});
  }
  await page.setContent('<!doctype html><html><head>'+styles+override+'</head><body>'+body+'</body></html>');await page.evaluate(()=>document.fonts.ready);
  const overflow=await page.locator('.card-content').evaluateAll(es=>es.some(e=>e.scrollHeight>e.clientHeight+2));if(overflow)throw Error('Text overflow');
  const f=path.join(temp,`${s}-${side}.pdf`);await page.pdf({path:f,preferCSSPageSize:true,printBackground:true});
  records.push({sheet:s+1,side,cards});
 }
 await browser.close();
 execFileSync('python',[path.join(__dirname,'Finish Complete Cricut Pack.py'),temp,out]);
 fs.copyFileSync(path.join(root,'Cricut/Two-Sided/Front Sheets/01 - Ponderer Telepath.png'),path.join(out,'Cricut - Four Card Layout.png'));
 fs.writeFileSync(path.join(out,'Layout Manifest.json'),JSON.stringify({finished_card_mm:[63,88],cricut_upload_mm:[132,182],source:'User supplied PondererSession4WithBleed.pdf',cutting:'Reuse the unchanged Ponderer Print Then Cut project for every sheet.',records},null,2));
 fs.rmSync(temp,{recursive:true});console.log('Built eight-page duplex pack with original framed backs and one reusable Cricut layout.');
})();
