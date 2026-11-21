const fs=require('fs'),path=require('path');
const {chromium}=require('playwright');
const {execFileSync}=require('child_process');
const root=path.resolve(__dirname,'..'),repo=path.join(__dirname,'vendor'),assets=path.join(__dirname,'Assets');
function datauri(file){const mime=file.endsWith('.svg')?'image/svg+xml':file.endsWith('.png')?'image/png':'font/ttf';return `data:${mime};base64,${fs.readFileSync(file).toString('base64')}`;}
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:1200,height:1200},deviceScaleFactor:6});
 const cards=JSON.parse(fs.readFileSync(path.join(root,'Session 4 Cards.json')));
 const settings=JSON.parse(fs.readFileSync(path.join(root,'Source/Card Settings.json')));
 const icons={};for(const n of new Set(cards.flatMap(c=>[c.icon_front,c.icon_back])))icons[n]=datauri(path.join(assets,n+(n.startsWith('p2e-')?'.png':'.svg')));
 const css=fs.readFileSync(repo+'/css/cards.css','utf8');
 let fonts='';for(const [suffix,weight,style] of [['Regular',400,'normal'],['Bold',700,'normal'],['Italic',400,'italic'],['BoldItalic',700,'italic']])fonts+=`@font-face{font-family:CardSans;src:url('${datauri(path.join(assets,'Fonts','LiberationSans-'+suffix+'.ttf'))}') format('truetype');font-weight:${weight};font-style:${style};}`;
 const layout=`
 ${fonts}
 *{box-sizing:border-box}body{margin:0;background:transparent}
 .card{flex:none;break-inside:avoid}.card-content{position:relative!important;inset:auto!important;height:100%!important;font-family:CardSans,sans-serif}
 .card-subtitle{font-family:CardSans,sans-serif;text-align:left}
 .card-header{display:grid;grid-template-columns:minmax(0,1fr) 7mm;align-items:center}
 .card-header>.card-title{padding-left:1mm;font-size:10pt;line-height:3.5mm;height:auto;min-height:8mm;white-space:normal;display:flex;align-items:center}
 .card-emblem{width:6.5mm;height:6.5mm;object-fit:contain;justify-self:end}
 .sheet{width:215.9mm;height:279.4mm;display:flex;justify-content:center;align-items:center;break-after:page}
 .sheet:last-child{break-after:auto}.grid{display:grid;grid-template-columns:repeat(3,63mm);grid-template-rows:repeat(3,88mm);gap:2mm}
 .empty{width:63mm;height:88mm}
 .back{width:63mm;height:88mm;border-radius:1.0583mm;padding:4mm;color:white;display:flex;font-family:CardSans,sans-serif}
 .back-frame{width:100%;border:0.45mm solid #ffffffa0;border-radius:2mm;display:flex;align-items:center;justify-content:center;flex-direction:column;padding:4mm;text-align:center}
 .back-frame img{width:29mm;height:29mm;object-fit:contain;margin:5mm 0}
 .back-name{font-weight:700;font-size:12pt;line-height:1.2}.back-category{font-size:9pt}.back-size{font-size:7pt;opacity:.8;margin-top:5mm}
 @page{size:Letter;margin:0}@media print{*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
 `;
 await page.setContent('<html><head><style>'+css+layout+'</style></head><body></body></html>');
 await page.addScriptTag({path:repo+'/js/common.js'});await page.addScriptTag({path:repo+'/js/cards.js'});
 await page.evaluate(icons=>{window.cardIcons=icons;card_element_icon=function(c){return `<img class="card-emblem" alt="${c.icon_front}" src="${window.cardIcons[c.icon_front]}">`;};},icons);
 const fronts=await page.evaluate(({cards,settings})=>cards.map(c=>card_generate_front(c,{...default_card_options(),...settings},{isPreview:false})),{cards,settings});
 const backs=cards.map(c=>`<div class="card back" style="background:${c.color_back}"><div class="back-frame"><div class="back-category">${c.reward_category}</div><img src="${icons[c.icon_back]}" alt="${c.icon_back}"><div class="back-name">${c.title}</div></div></div>`);
 const expanded=[];cards.forEach((c,i)=>{for(let n=0;n<c.count;n++)expanded.push(i);});
 const empty='<div class="empty"></div>';
 function sheets(ids,duplex){let html='';for(let i=0;i<ids.length;i+=9){const slots=ids.slice(i,i+9);while(slots.length<9)slots.push(null);html+='<div class="sheet"><div class="grid">'+slots.map(n=>n===null?empty:fronts[n]).join('')+'</div></div>';if(duplex){const mirror=[2,1,0,5,4,3,8,7,6];html+='<div class="sheet"><div class="grid">'+mirror.map(j=>slots[j]===null?empty:backs[slots[j]]).join('')+'</div></div>';}}return html;}
 const frontHTML=sheets(expanded,false);
 await page.evaluate(html=>document.body.innerHTML=html,frontHTML);await page.evaluate(()=>document.fonts.ready);
 const checks=await page.locator('.card').evaluateAll(els=>els.map(el=>{const b=el.getBoundingClientRect(),c=el.querySelector('.card-content-container');return {title:el.querySelector('.card-title').innerText,width:b.width,height:b.height,scroll:c.scrollHeight,client:c.clientHeight,overflow:[...c.children].some(x=>x.getBoundingClientRect().bottom>c.getBoundingClientRect().bottom+1),images:[...el.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth>0)};}));
 fs.writeFileSync(root+'/Source/Layout Check.json',JSON.stringify(checks,null,2));
 if(checks.some(x=>x.overflow||x.scroll>x.client+1||!x.images)){console.log(checks);await page.screenshot({path:'/tmp/session4-overflow.png',fullPage:true});await browser.close();process.exit(2);}
 const exports=[['Session 4 Cards',expanded,false],['Session 4 Cards - Duplex',expanded,true],['Ponderer Telepath',[0,1,2,3],false],['Ponderer Telepath - Duplex',[0,1,2,3],true]];
 for(const [name,ids,duplex] of exports){const html=sheets(ids,duplex);await page.evaluate(html=>document.body.innerHTML=html,html);await page.evaluate(()=>document.fonts.ready);const temp=fs.mkdtempSync('/tmp/session4-pdf-'),parts=[];
 for(const [i,chunk] of html.split(/(?=<div class="sheet">)/).filter(Boolean).entries()){
  await page.evaluate(h=>document.body.innerHTML=h,chunk);await page.evaluate(()=>document.fonts.ready);
  const f=path.join(temp,i+'.pdf');await page.pdf({path:f,preferCSSPageSize:true,printBackground:true});parts.push(f);
 }
 execFileSync('python',['-c','import sys; from pypdf import PdfWriter; w=PdfWriter(); [w.append(p) for p in sys.argv[2:]]; w.write(sys.argv[1])',root+'/'+name+'.pdf',...parts]);fs.rmSync(temp,{recursive:true});fs.writeFileSync(root+'/'+name+'.html','<!doctype html><html><head><meta charset="utf-8"><title>'+name+'</title><style>'+css+layout+'</style></head><body>'+html+'</body></html>');}
 fs.mkdirSync(root+'/Cricut/Individual Backs',{recursive:true});const manifest=[];
 for(let i=0;i<cards.length;i++){const name=String(i+1).padStart(2,'0')+' - '+cards[i].title.replace(/[^a-zA-Z0-9 -]/g,'')+'.png';for(const [folder,html] of [['Individual Cards',fronts[i]],['Individual Backs',backs[i]]]){await page.evaluate(html=>document.body.innerHTML=html,html);await page.evaluate(()=>document.fonts.ready);await page.evaluate(()=>{const card=document.querySelector('.card');card.style.transform='scale(1.0583333333333333)';card.style.transformOrigin='top left';});await page.screenshot({path:root+'/Cricut/'+folder+'/'+name,clip:{x:0,y:0,width:252,height:352},omitBackground:true});}manifest.push({file:name,title:cards[i].title,count:cards[i].count});}
 fs.writeFileSync(root+'/Source/PNG Manifest.json',JSON.stringify(manifest,null,2));
 console.log(`Rendered ${expanded.length} fronts, matching backs, four PDFs, and individual PNGs. Text fit and icon checks passed.`);await browser.close();
})();
