// node capa.cjs <saida.png> '{"img":"28","dy":0,"n":4,"p":"Parashá Shemot","a":"4ª aliá · Êxodo 3:1–15","g":"O fogo que não consome"}'
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const o=JSON.parse(process.argv[3]),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.error(e));await p.goto('file://'+__dirname+'/cena3.html');
const R=await p.evaluate(async o=>{await Promise.all(['700 9px FR','700 9px FH','500 9px HB','700 9px HB'].map(f=>document.fonts.load(f,'aא')));
const I=new Image();I.src=`../zi/img/${o.img}.png`;await I.decode();const dy=o.dy||0,cv=x.canvas;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.imageSmoothingQuality='high';
if(dy>0){x.drawImage(I,0,0,I.width,6,0,0,W,dy+4)}x.filter='contrast(1.12) saturate(1.05)';{const z=o.z||1;x.drawImage(I,(W-W*z)*(o.fx??.5),dy,W*z,H*z)}x.filter='none';
let G=x.createLinearGradient(0,0,0,H);for(const[k,a]of[[0,.88],[.3,.78],[.45,.12],[.68,0],[.8,.6],[1,.92]])G.addColorStop(k,`rgba(9,8,8,${a})`);x.fillStyle=G;x.fillRect(0,0,W,H);
const fit=(s,y,z,c,m=980)=>{x.save();x.font=`700 ${z}px FR`;const w=x.measureText(s).width;x.restore();T(s,y,Math.min(z,z*m/w),{c})};
fit('DESVENDE OS',235,92,'#f6efe2');fit(o.n+' CÓDIGOS',440,214,'#fbf6ea',1000);fit('ESPIRITUAIS',570,132,'#8fe0d8',900);
perg(x,540,622,820);fit(o.p,712,74,'#fffaf0',680);
fit('E MUDE SUA VIDA',1640,124,'#fbf6ea',980);fit(o.g,1520,66,'#8fe0d8',960);sm(o.a,1712,{c:'#f0e6d5'});
return cv.toDataURL('image/png').split(',')[1]},o);fs.writeFileSync(process.argv[2],Buffer.from(R,'base64'));await b.close()})();
