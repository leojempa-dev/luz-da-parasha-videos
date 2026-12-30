// node video.cjs <base> [t1,t2,...]  -> stills, ou vídeo completo com 4 processos
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs');
const base=process.argv[2],D=JSON.parse(fs.readFileSync(base+'.json')),FPS=30,N=4;
const pg=async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/cena3.html');await p.evaluate(d=>init(d),D);return[b,p]};
(async()=>{const t0=Date.now();if(process.argv[3]){const[b,p]=await pg();for(const t of process.argv[3].split(','))fs.writeFileSync(`${base}_${t}.jpg`,Buffer.from(await p.evaluate(t=>shot(t),+t),'base64'));await b.close();console.log((Date.now()-t0)/1e3);return}
const SEG=process.env.SEG?process.env.SEG.split(',').map(s=>s.split('-').map(Number)):[[0,D.dur]],TT=SEG.flatMap(([a,b])=>[...Array(Math.round((b-a)*FPS)).keys()].map(i=>a+i/FPS));const F=TT.length,Q=Math.ceil(F/N),parts=[];
await Promise.all([...Array(N).keys()].map(async w=>{const[b,p]=await pg(),o=`${base}.p${w}.mp4`;parts[w]=o;const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',o],{stdio:['pipe','inherit','inherit']});
for(let i=w*Q;i<Math.min(F,(w+1)*Q);i++){const B=Buffer.from(await p.evaluate(t=>shot(t),TT[i]),'base64');if(!ff.stdin.write(B))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>c?j(c):r()));await b.close()}));
fs.writeFileSync(base+'.txt',parts.map(p=>`file '${require('path').resolve(p)}'`).join('\n'));
execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',base+'.txt','-i',(process.env.WAV||base+'.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',base+'.mp4'],{stdio:'inherit'});console.log('ok',(Date.now()-t0)/1e3)})();
