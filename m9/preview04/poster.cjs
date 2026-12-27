// Poster layout for Node + @napi-rs/canvas, with Noto CJK, Inter and DejaVu Sans Mono.
// Pass Andrew Xu's original photograph as argv[2]. See CREDITS.md for source and license.
// Preserve the entire frame. No redraw, filters, overlays or background replacement.
const fs=require('node:fs'),crypto=require('node:crypto');
const {createCanvas,Path2D,loadImage}=require('@napi-rs/canvas');
const photo=fs.readFileSync(process.argv[2]);
if(crypto.createHash('sha256').update(photo).digest('hex')!=='67830a8ee50f4357fd3aa5eae2df94d3fb2f306bda8e11634188348cb2d3c568')throw Error('Unexpected photograph');
const black='#161616',white='#f7f4ec',gray='#c3c2bc',red='#e6393e',sans='Inter',mono='DejaVu Sans Mono';
async function make(){
 const img=await loadImage(photo);
 if(img.width!==4592||img.height!==3056)throw Error('Unexpected source geometry');
 for(const [i,lang] of ['zh-Hant','en','ja'].entries()){
  const c=createCanvas(1440,1800),g=c.getContext('2d');
  const local=['Noto Sans CJK TC',sans,'Noto Sans CJK JP'][i];
  const headline=['Noto Serif CJK TC','Liberation Serif','Noto Serif CJK JP'][i];
  function rect(x,y,w,h,col){g.fillStyle=col;g.fillRect(x,y,w,h)}
  function text(s,x,y,n,col=white,f=sans,bold=false,width=1304,align='left'){
   g.font=(bold?'bold ':'')+n+'px "'+f+'"';
   const measured=g.measureText(s).width;
   if(measured>width)throw Error(s+' overflows: '+measured+' / '+width);
   g.textAlign=align;g.fillStyle=col;g.fillText(s,x,y)
  }
  function l(t){return t[i]}
  rect(0,0,1440,1800,black);
  g.save();g.translate(67,49);g.scale(1.12,1.12);g.translate(-22,-22);
  g.fillStyle=white;g.fill(new Path2D('M22 22H44V25.5H25.5V44H22ZM39 34H45.5L54 49L62.5 34H69V68H62.5V46.5L54 63L45.5 46.5V68H39ZM82.5 56H86V78H64V74.5H82.5Z'));rect(64,82,22,4,red);g.restore();
  text('M Private Darkroom',167,100,43,white,sans,true);
  text('0.4  /  PREVIEW 1',1373,97,29,white,mono,false,490,'right');
  rect(67,151,1306,1,'#63615d');
  text('M9',59,354,196,white,sans,true,364);
  rect(427,202,5,143,red);
  text(l(['一張照片，七種色彩。','One frame, seven looks.','一枚の写真、七つの色。']),483,277,l([77,84,72]),white,headline,false,899);
  text('LEICA M9    /    M-E  (TYP 220)',487,345,30,gray,mono,false,870);
  g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  const h=1440*img.height/img.width;
  g.drawImage(img,0,401,1440,h);
  const y=Math.round(401+h);
  const labels=['CCD Classic','Forest Chrome','Amber Negative','Tokyo Night','Portrait 160','Cinema 250','Tungsten 500'];
  const colors=['#b53431','#425944','#c28243','#275770','#ce957d','#4e847d','#e0a449'];
  rect(0,y,1440,1800-y,white);
  labels.forEach((v,j)=>{rect(67+187*j,y+41,179,40,colors[j]);text(v,67+187*j+89.5,y+117,21,black,sans,true,181,'center')});
  text(l(['電腦上比較 7 款色彩，Android 上用 40 款 LUT 顯影。','Compare 7 looks on desktop. Develop with 40 LUTs on Android.','パソコンで7種類を比較。Android版では40種類のLUTで現像。']),66,y+203,l([46,40,43]),black,local,true);
  text(l(['非官方預覽版。機身不支援從 SD 卡直接換色，尚未真機驗證。','Unofficial preview. No in-camera SD selection. Hardware untested.','非公式プレビュー版。カメラ本体でのSDカードからの色切り替えは未対応。実機未検証。']),68,y+260,l([30,30,28]),'#4a4743',local);
  rect(67,y+301,1306,1,'#99958e');
  text('github.com/marvinsir/leica-m-darkroom',67,y+353,30,black,mono,false,854);
  text('© 2026 Marvin',1373,y+353,29,black,sans,true,380,'right');
  text('Photo  “Leica M9 (front)”  © Andrew Xu   /   Wikimedia Commons   /   CC BY-SA 2.0   /   creativecommons.org/licenses/by-sa/2.0/',67,y+403,21,'#514e48',sans,false);
  fs.writeFileSync(__dirname+'/Poster-'+lang+'.jpg',c.toBuffer('image/jpeg',94));
 }
}
make().catch(e=>{console.error(e);process.exitCode=1});
