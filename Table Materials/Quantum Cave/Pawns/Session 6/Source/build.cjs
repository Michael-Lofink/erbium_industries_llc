const fs=require('fs'), sharp=require('sharp')
process.chdir(__dirname+'/..')
// Units are hundredths of an inch, as in the Expanded Kit. Each unit prints at six pixels.
const pieces=[['PPPPP','#99501c','#e9ae53'],['Chief','#403e75','#b7b0ed']]
const wrap='M20 0H70L90 35V373L70 408H20L0 373V35Z'
const article=(w,h,d)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w/100+'in" height="'+h/100+'in" viewBox="0 0 '+w+' '+h+'">'+d+'</svg>\n'
const save=(f,w,h,d)=>fs.writeFileSync(f+'.svg',article(w,h,d))
const txt=(x,y,label,size,color)=>'<text x="'+x+'" y="'+y+'" font-family="Liberation Sans" font-weight="bold" font-size="'+size+'" fill="'+color+'" text-anchor="middle">'+label+'</text>'
const pos=(x,y,d)=>'<g transform="translate('+x+' '+y+')">'+d+'</g>'
const invert=d=>'<g transform="translate(90 408) rotate(180)">'+d+'</g>'
const markup=(w,h,d)=>Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="'+w*6+'" height="'+h*6+'" viewBox="0 0 '+w+' '+h+'">'+d+'</svg>')
const fold=[35,200,208,373]
let art='',shapes='',score='',preview=''
for(let i=0;i<pieces.length;i++){
 const [name,c,a]=pieces[i], label=name.toUpperCase(), x=110*i
 const src=fs.readFileSync('Source/'+name+'.png').toString('base64')
 const img='<image x="5" y="214" width="80" height="130" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,'+src+'"/>'
 const design='<rect x="0" y="208" width="90" height="165" fill="'+c+'"/><rect x="3" y="211" width="84" height="136" fill="white"/>'+img+'<rect x="3" y="347" width="84" height="1.4" fill="'+a+'"/>'+txt(45,365,label,14,'white')
 preview+=pos(i*100+6,-202,design)
 const panel=design+txt(45,393,label,9.5,c)
 const strip='<path fill="white" d="'+wrap+'"/>'+panel+invert(panel)+fold.map(y=>'<path d="M1 '+y+'h88" stroke="#8796a0" stroke-width=".65" stroke-dasharray="3 2.75"/>').join('')
 const disc='<circle cx="50" cy="50" r="50" fill="'+c+'"/><circle cx="50" cy="50" r="46" fill="white"/><path d="M5 50h90" stroke="#82919b" stroke-width=".75" stroke-dasharray="3 3"/>'+txt(50,22,label,10.5,c)+'<g transform="translate(100 100) rotate(180)">'+txt(50,22,label,10.5,c)+'</g>'
 art+=pos(x,0,strip)+pos(x,428,disc)
 shapes+=pos(x,0,'<path d="'+wrap+'"/>')+pos(x,428,'<circle cx="50" cy="50" r="50"/>')
 score+=fold.map(y=>'M'+x+' '+(y-35)+'h90').join('')
}
save('Score',200,338,'<path fill="none" stroke="black" stroke-width="0.1" d="'+score+'"/>')
save('Cardstock-Outlines',210,528,shapes)
save('Base-Backings',220,100,'<circle cx="50" cy="50" r="50"/><circle cx="170" cy="50" r="50"/>')
save('Optional-Cores',190,155,'<rect width="85" height="155"/><rect x="105" width="85" height="155"/>')
async function render(){
 await sharp(markup(210,528,art)).withMetadata({density:600}).png().toFile('PPPPP-and-Chief.png')
 await sharp(markup(202,177,preview)).resize(640).png().toFile('Source/Faces.png')
}
render().catch(e=>{console.error(e);process.exitCode=1})
