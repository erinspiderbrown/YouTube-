// node shoot.cjs SCENE OUT FPS [t0,t1,...]  -> jpgs of given times, or mp4 frames i%N==K
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,s,out,fps,ts,K='0',N='1']=process.argv;
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(d);});}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('console',m=>/error/i.test(m.type())&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/index.html?s=${s}`);await p.waitForFunction('window.ready',{timeout:40000});const dur=await p.evaluate('dur');
const L=ts&&ts!='all'?ts.split(',').map(Number):Array.from({length:Math.round(dur*fps)},(_,i)=>i/fps);fs.mkdirSync(out,{recursive:true});const t0=Date.now();let n=0;
for(let i=0;i<L.length;i++){if(i%N!=K)continue;const f=`${out}/${s}_${String(i).padStart(4,'0')}.jpg`;if(ts=='all'&&fs.existsSync(f))continue;await p.evaluate(t=>F(t),L[i]);fs.writeFileSync(f,await p.screenshot({type:'jpeg',quality:95}));n++;}
console.log(s,n,((Date.now()-t0)/n|0)+'ms/frame');await b.close();srv.close();})();
