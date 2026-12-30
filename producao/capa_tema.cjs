// t: linhas [texto,y,tamanho,cor b|c|f,largura]; l: cima|baixo; py: pergaminho. Cada vídeo com tema e desenho próprios.
// node capa.cjs <saida.png> '{"img":"28","dy":0,"n":4,"p":"Parashá Shemot","a":"4ª aliá · Êxodo 3:1–15","g":"O fogo que não consome"}'
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const o=JSON.parse(process.argv[3]),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.error(e));await p.goto('file://'+__dirname+'/cena3.html');
const R=await p.evaluate(async o=>{await Promise.all(['700 9px FR','700 9px FH','500 9px HB','700 9px HB'].map(f=>document.fonts.load(f,'aא')));
const I=new Image();I.src=`../zi/img/${o.img}.png`;await I.decode();const dy=o.dy||0,cv=x.canvas;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.imageSmoothingQuality='high';
if(dy>0){x.drawImage(I,0,0,I.width,6,0,0,W,dy+4)}x.filter='contrast(1.12) saturate(1.05)';{const z=o.z||1;x.drawImage(I,(W-W*z)*(o.fx??.5),dy,W*z,H*z)}x.filter='none';
for(const[X,Y,w,q,dx,ddy]of o.tapa||[]){const c=document.createElement('canvas');c.width=w;c.height=q;const g=c.getContext('2d');g.filter='blur(0px)';g.drawImage(cv,X+dx,Y+ddy,w,q,0,0,w,q);g.globalCompositeOperation='destination-in';const r=g.createRadialGradient(w/2,q/2,0,w/2,q/2,w/2);r.addColorStop(.6,'#000');r.addColorStop(1,'rgba(0,0,0,0)');g.save();g.translate(0,0);g.scale(1,q/w);g.translate(0,(w-q)/2*0);g.fillStyle=(()=>{const z=g.createRadialGradient(w/2,w/2,0,w/2,w/2,w/2);z.addColorStop(.6,'#000');z.addColorStop(1,'rgba(0,0,0,0)');return z})();g.fillRect(0,0,w,w);g.restore();x.drawImage(c,X,Y)}
{const fim=dy+H*(o.z||1);if(fim<H){const g=x.createLinearGradient(0,fim-420,0,fim-4);g.addColorStop(0,'rgba(9,8,8,0)');g.addColorStop(1,'rgba(9,8,8,1)');x.fillStyle=g;x.fillRect(0,fim-420,W,420);x.fillStyle='rgb(9,8,8)';x.fillRect(0,fim-5,W,H)}}
const baixo=o.l=='baixo',S=baixo?[[0,.5],[.12,.1],[.42,0],[.56,.5],[.7,.86],[1,.95]]:[[0,.9],[.28,.8],[.45,.12],[.7,0],[.82,.6],[1,.92]];
let G=x.createLinearGradient(0,0,0,H);for(const[k,a]of S)G.addColorStop(k,`rgba(9,8,8,${a})`);x.fillStyle=G;x.fillRect(0,0,W,H);
const fit=(s,y,z,c,m=980)=>{x.save();x.font=`700 ${z}px FR`;const w=x.measureText(s).width;x.restore();T(s,y,Math.min(z,z*m/w),{c})};
for(const[s,y,z,c,m]of o.t)fit(s,y,z,{b:'#fbf6ea',c:'#8fe0d8',f:'#f0a469'}[c]||c,m);
if(o.py){perg(x,540,o.py,760);fit(o.p,o.py+88,64,'#fffaf0',620)}
return cv.toDataURL('image/png').split(',')[1]},o);fs.writeFileSync(process.argv[2],Buffer.from(R,'base64'));await b.close()})();
