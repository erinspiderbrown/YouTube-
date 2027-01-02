// node render.cjs shots.json NAME[,NAME] OUTDIR [stillTime]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const TH='/tmp/claude-0/s/851109951036/scratchpad/mun/web/node_modules/three';
(async()=>{const S=JSON.parse(fs.readFileSync(process.argv[2])),names=process.argv[3].split(','),out=process.argv[4],still=process.argv[5];
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];const f=u.startsWith('/three/')?path.join(TH,u.slice(6)):path.join(__dirname,'board.html');r.setHeader('content-type',f.endsWith('.js')?'text/javascript':'text/html');fs.createReadStream(f).on('error',()=>{r.statusCode=404;r.end()}).pipe(r)}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/`);await p.waitForFunction('window.ready',null,{timeout:60000});
const grab=t=>p.evaluate(t=>{window.frame(t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)},t).then(d=>Buffer.from(d.split(',')[1],'base64'));
for(const n of names){const q=S[n];await p.evaluate(q=>window.setShot(q),q);const t0=Date.now();
 if(still!==undefined){fs.writeFileSync(`${out}/${n}.jpg`,await grab(+still));console.log(n,Date.now()-t0,'ms');continue}
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',`${out}/rc_b_${n}.mp4`]);
 for(let i=0;i<q.dur*24;i++)if(!ff.stdin.write(await grab(i/24)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(n,((Date.now()-t0)/1000).toFixed(0),'s')}
await b.close();srv.close()})();
