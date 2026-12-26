// Original vector artwork and typography. Run with Node and @napi-rs/canvas on a system with Noto CJK.
const {createCanvas,Path2D}=require('@napi-rs/canvas'),fs=require('fs');
const ivory='#f4f0e7',ink='#171719',red='#c42e36',sans='Liberation Sans',mono='DejaVu Sans Mono';
for(let [i,lang] of ['zh-Hant','en','ja'].entries()){
let c=createCanvas(1440,1800),g=c.getContext('2d'),font=['Noto Sans CJK TC',sans,'Noto Sans CJK JP'][i];
function rect(x,y,w,h,color,r=0){g.fillStyle=color;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function txt(s,x,y,n,color=ivory,f=sans,b=true,w=1320,align='left'){
 g.font=(b?'bold ':'')+n+'px "'+f+'"';g.fillStyle=color;g.textAlign=align;g.fillText(s,x,y,w)}
function circle(x,y,r,color){g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fillStyle=color;g.fill()}
function grad(x,y,x1,y1,cols){let v=g.createLinearGradient(x,y,x1,y1);cols.forEach((a,j)=>v.addColorStop(j/(cols.length-1),a));return v}
function band(x,y,w,h,cols,r=0){rect(x,y,w,h,grad(x,y,x+w,y,cols),r)}
function ring(r,w,color){g.lineWidth=w;g.strokeStyle=color;g.beginPath();g.arc(0,0,r,0,Math.PI*2);g.stroke()}
rect(0,0,1440,1800,ivory);
rect(0,0,1440,1212,ink);rect(0,422,1440,790,red);
g.save();g.translate(67,55);g.scale(1.19,1.19);g.translate(-22,-22);
g.fillStyle=ivory;g.fill(new Path2D('M22 22H44V25.5H25.5V44H22ZM39 34H45.5L54 49L62.5 34H69V68H62.5V46.5L54 63L45.5 46.5V68H39ZM82.5 56H86V78H64V74.5H82.5Z'));rect(64,82,22,4,'#f1434b');g.restore();
txt('M Private Darkroom',173,109,47);txt('0.4    /    PREVIEW  1',1373,106,29,ivory,mono,false,440,'right');
rect(66,162,1308,2,'#6e6962');
txt(['七種色彩，從一張照片開始。','One frame. Seven looks.','一枚の写真、七つの色。'][i],60,300,[91,112,104][i],ivory,font,true,1330);
txt(['M9 與 M-E 的色彩預覽','COLOR STUDIES FOR M9 AND M-E','M9とM-Eのためのカラープレビュー'][i],69,379,39,'#d4ccc0',font,false);
g.save();g.beginPath();g.rect(0,422,1440,790);g.clip();
let v=grad(0,422,1320,1200,['#9e1f2a','#cf3034','#f15b3c']);rect(0,422,1440,790,v);
g.save();g.translate(722,918);g.rotate(-.105);
g.shadowColor='#430f13aa';g.shadowBlur=60;g.shadowOffsetX=26;g.shadowOffsetY=35;rect(-604,-283,1208,656,'#131316',60);g.shadowColor='transparent';
const metal=['#4b4a4a','#adaba7','#38393a','#16171a','#47474b','#1d1d20'];
band(-441,-349,159,85,metal,14);for(let x=-437;x<-281;x+=6)rect(x,-343,2,61,'#100f0f88');
band(-546,-330,70,69,metal,10);band(-563,-311,107,53,metal,7);
band(-104,-312,194,52,metal,8);
band(-604,-286,1208,655,['#161619','#363738','#151518','#232527','#090a0b'],54);
band(-604,-283,1208,180,['#424345','#666766','#414244','#2b2b2e','#3e4042','#141618'],42);
rect(-604,-148,1208,44,grad(-600,0,600,0,['#424345','#666766','#414244','#2b2b2e','#3e4042','#141618']));
rect(-570,-283,1124,4,'#a4a09a');rect(-604,-106,1208,6,'#090909');
for(let y=-96;y<336;y+=7)for(let x=-598;x<601;x+=9){let n=(Math.sin(x*65+y*17)+1);rect(x+n*1.3,y+n,4+n,2,'rgba(170,161,145,'+(0.035+n*.052)+')',1)}
txt('M9',-521,-164,55,'#eae6dc',sans,false);
for(let [x,w] of [[-151,110],[116,129],[351,191]]){
 rect(x-6,-251,w+12,117,'#9d9c93',10);rect(x-4,-249,w+8,114,'#141517',9);rect(x+6,-241,w-12,96,grad(x,-236,x+w,-166,x===116?['#aea695','#d7d5c5','#6c6d67']:['#1d222a','#314447','#0d151c','#272d36']),6);
 if(x===116){for(let j=12;j<w-9;j+=5)rect(x+j,-237,2,88,'#504f4a74')}
 else{rect(x+15,-235,w*.36,7,'#9fc7c582');circle(x+w*.52,-187,23,'#090d1880');circle(x+w*.55,-197,8,'#9eccc84b')}
}
rect(-591,298,1185,8,'#0b0c0d');
circle(-264,-8,45,'#0d1011');circle(-264,-8,39,grad(-292,-26,-229,14,['#cdc7bd','#383537','#9b9791']));
g.save();g.translate(291,50);g.rotate(-.48);band(-11,-23,26,117,metal,10);circle(2,-19,17,'#8d8a7e');g.restore();
g.translate(0,89);g.shadowColor='#060607';g.shadowBlur=40;g.shadowOffsetX=18;g.shadowOffsetY=14;circle(0,0,343,'#090a0a');g.shadowColor='transparent';
for(let [r,col] of [[338,'#969592'],[334,'#101113'],[324,'#424549'],[319,'#19191b'],[298,'#0a0b0e'],[286,'#666562'],[282,'#191b1e'],[218,'#646365'],[212,'#090b0e']])circle(0,0,r,col);
for(let j=0;j<180;j++){g.rotate(Math.PI/90);rect(-1.8,-332,3.7,30,grad(0,-332,0,-302,['#696868','#252626']))}
for(let k=0;k<9;k++)ring(214-k*4,1.5,'#4b4d4f');
for(let [s,pos] of [['M   P R I V A T E   D A R K R O O M',0],['3 5    /    2 . 0',Math.PI]]){
 g.save();g.rotate(pos-(s.length-1)*.035);for(let ch of s){txt(ch,0,-241,26,'#e0ddce',sans,true,24,'center');g.rotate(.07)}g.restore()}
circle(-245,0,6,'#cb4045');circle(245,0,6,'#cb4045');
let glass=g.createRadialGradient(-32,-28,2,0,0,182);['#090d11','#19242b','#152424','#53413c','#0b1013'].forEach((col,q)=>glass.addColorStop(q/4,col));circle(0,0,182,glass);
for(let q=0;q<10;q++){g.rotate(Math.PI/5);g.fillStyle=q%2?'#16181d':'#22232b';g.fill(new Path2D('M-60 -117L42 -117L112 -26L43 -65Z'))}
circle(0,0,76,'#050808');
g.save();g.beginPath();g.arc(0,0,177,0,Math.PI*2);g.clip();g.rotate(-.25);
for(let j=0;j<7;j++)rect(-162+j*37,-151,27,95,grad(0,-151,0,-56,[['#ffe9b1','#f5b36f','#ff7867','#af4052','#916596','#5c91b1','#3ab5b3'][j]+'bb','#f3e5ce03']),3);
g.restore();circle(-58,-43,16,'#f1ceb092');circle(-36,-41,5,'#ffffffaa');ring(150,3,'#d961414c');ring(130,2,'#6499968d');ring(85,3,'#9d687844');
g.restore();g.restore();
let colors=['#b93229','#445738','#ca823c','#23536c','#ca8d72','#51817e','#d69c53'];
let labels=['CCD','FRST','AMBR','TYO','P160','C250','T500'];
colors.forEach((color,j)=>{let x=67+j*188;rect(x,1264,176,64,color);txt(labels[j],x,1367,25,ink,mono,false)});
txt(['在電腦上選色。用 Android 顯影。','Pick on desktop. Develop on Android.','パソコンで色を選び、Androidで現像。'][i],66,1485,65,ink,font,true,1309);
txt(['電腦預覽 7 款  ／  Android 內建 40 款  ／  繁中・英・日','7 desktop profiles   /   40 Android looks   /   中文 · EN · 日本語','PCで7種類を比較  ／  Android版は40種類  ／  繁中・英・日'][i],68,1555,36,ink,i===1?'Noto Sans CJK JP':font,false,1304);
txt(['非官方預覽版。機身不支援直接讀卡換色，尚未真機驗證。','Unofficial preview. No in-camera SD selection. Hardware untested.','非公式プレビュー。カメラ本体でのSDカードからの色切替は未対応。実機未検証。'][i],68,1624,29,'#7a262c',font,false,1302);
rect(66,1686,1308,2,'#928e85');txt('github.com/marvinsir/leica-m-darkroom',67,1750,30,ink,mono,false);txt('© 2026  Marvin',1374,1750,29,ink,sans,true,380,'right');
fs.writeFileSync(__dirname+'/Poster-'+lang+'.jpg',c.toBuffer('image/jpeg',91))
}
