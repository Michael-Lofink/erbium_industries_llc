const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
(async()=>{const dir=path.resolve(__dirname,'..');const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:500,height:500},deviceScaleFactor:6});
const svg=fs.readFileSync(path.join(dir,'Electrical Discharge - Artwork.svg'),'utf8');
await page.setContent('<style>html,body{margin:0;background:transparent}svg{width:500px;height:500px;display:block}</style>'+svg);
await page.screenshot({path:path.join(dir,'Electrical Discharge - Print Then Cut.png'),omitBackground:true});
await page.goto('file://'+path.join(dir,'Electrical Discharge - Letter.html'));
await page.pdf({path:path.join(dir,'Electrical Discharge - Letter.pdf'),preferCSSPageSize:true,printBackground:true});
await browser.close();console.log('Rendered 3000px transparent PNG and Letter PDF.');})();
