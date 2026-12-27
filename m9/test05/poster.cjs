// Poster layout for Node + @napi-rs/canvas, with Noto CJK, Inter and DejaVu Sans Mono.
// Use the full 1440 x 958 photo panel from the credited 0.4 print master.
// Run with Node, @napi-rs/canvas, the fonts above and the 0.5 emulator capture.
const fs=require('node:fs'),crypto=require('node:crypto');
const {createCanvas,Path2D,loadImage}=require('@napi-rs/canvas');
const photo=fs.readFileSync(__dirname+'/../preview04/Poster-zh-Hant.jpg');
if(crypto.createHash('sha256').update(photo).digest('hex')!=='ade380cb9067f5f45fcc7a83419588cb1249d0c93e5d9faa55019ccb330c6003')throw Error('Unexpected photograph');
const black='#161616',white='#f7f4ec',gray='#c3c2bc',red='#e6393e',sans='Inter',mono='DejaVu Sans Mono';
async function make(){
 const img=await loadImage(photo);
 const lcd=await loadImage(__dirname+'/About.png');
 if(lcd.width!==320||lcd.height!==240||img.width!==1440||img.height!==1800)throw Error('Unexpected source geometry');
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
  text('0.5  /  CAMERA TEST  01',1373,97,29,white,mono,false,490,'right');
  rect(67,151,1306,1,'#63615d');
  text('5207',59,312,142,white,sans,true,420);
  text('/',479,303,112,red,sans,false,90);
  text('800T',574,312,142,white,sans,true,454);
  text('LEICA M9',1373,242,39,white,mono,true,336,'right');
  text('M-E  (TYP 220)',1373,306,31,gray,mono,false,340,'right');
  g.drawImage(img,0,401,1440,958,0,365,1440,958);
  const y=1323;
  rect(0,y,1440,1800-y,white);
  g.imageSmoothingEnabled=false;
  g.drawImage(lcd,67,y+42,360,270);
  text('ABOUT  /  SIMULATOR',67,y+354,24,black,mono,false,379);
  text(l(['換上新字體，保留原色調。','New type. Same looks.','書体を変えて、色はそのまま。']),478,y+109,l([65,80,61]),black,headline,true,904);
  text(l(['F5.6 字體、選單翻譯與 Marvin 標誌','F5.6 type, menu translations and Marvin’s logo','F5.6 フォント、メニューの翻訳、Marvin ロゴ']),481,y+178,l([40,36,38]),black,local,false,895);
  rect(482,y+222,57,5,red);
  text(l(['非官方測試版。尚未在真機上驗證。','Unofficial test build. Hardware untested.','非公式テスト版です。実機では未検証です。']),481,y+281,l([34,35,34]),'#534f48',local,true,893);
  text('github.com/marvinsir/leica-m-darkroom',481,y+354,28,black,mono,false,859);
  rect(67,y+390,1306,1,'#98968e');
  text('Photo  “Leica M9 (front)”  © Andrew Xu   /   Wikimedia Commons   /   CC BY-SA 2.0   /   creativecommons.org/licenses/by-sa/2.0/',67,y+441,21,'#514e48',sans,false);
  fs.writeFileSync(__dirname+'/M9-05-'+lang+'.jpg',c.toBuffer('image/jpeg',94));
 }
}
make().catch(e=>{console.error(e);process.exitCode=1});
