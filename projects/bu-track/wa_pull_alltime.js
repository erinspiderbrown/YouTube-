// Pulls World Athletics season top lists (all results, not best-per-athlete) through the site's own page, one request at a time.
const {chromium}=require('playwright'),fs=require('fs');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await chromium.launch();const p=await b.newPage();let H=null;
p.on('request',r=>{if(r.method()==='POST'&&/stats\/top-lists/.test(r.url())&&r.headers()['next-action'])H=r.headers()});
await p.goto('https://www.worldathletics.org/en/stats/top-lists/all-time?gender=men&discipline=5000m',{waitUntil:'domcontentloaded'});await sleep(5000);if(!H)throw Error('no action seen');
const h={};for(const k of ['next-action','next-router-state-tree','accept','content-type'])if(H[k])h[k]=H[k];
const D={m:{mile_sh:null,'3000_sh':null,'5000_sh':'10229562',mile:null,'3000':null,'5000':null},w:{}};
const get=async(id,y,pg)=>{const body=JSON.stringify([{mode:'all-time',season:'2026',disciplineId:id,areaScope:'world',regionCode:'',ageCategory:'senior',timing:'automatic',windReading:'regular',bestResultsOnly:false,limitByCountry:'all',page:pg,pageSize:50,startDate:'',endDate:''}]);
 for(let t=0;t<3;t++){const r=await p.evaluate(async([h,body])=>{const r=await fetch('/en/stats/top-lists/all-time',{method:'POST',headers:h,body});return [r.status,await r.text()]},[h,body]);
  if(r[0]===200){const m=r[1].split('\n').map(l=>l.replace(/^[0-9a-f]+:/,'')).find(l=>l.includes('"results"'));if(m)return JSON.parse(m)}
  if(r[0]===403||r[0]===429)throw Error('refused '+r[0]);await sleep(3000)}return null};
const find=(o)=>{if(o&&typeof o==='object'){if(Array.isArray(o.results))return o;for(const k in o){const f=find(o[k]);if(f)return f}}return null};
if(process.argv[2]==='probe'){for(const id of process.argv.slice(3)){const r=find(await get(id,2025,1));console.log(id,r?JSON.stringify({...r,results:undefined}).slice(0,300)+' '+r.results.slice(0,2).map(x=>x.result+' '+x.athlete.name+' '+x.athlete.genderCode+' '+x.venue):'none');await sleep(700)}}
else for(const job of process.argv.slice(2)){const [name,id,y]=job.split(':');const f=`at/${name}.json`;if(fs.existsSync(f))continue;let all=[],pg=1,tot=null;
 for(;;){const r=find(await get(id,y,pg));if(!r||!r.results.length)break;all.push(...r.results);if(r.results.length<50)break;pg++;await sleep(450)}
 fs.writeFileSync(f,JSON.stringify(all));console.log(name,y,all.length,all.length?all[all.length-1].result:'')}
await b.close()})().catch(e=>{console.log('ERR',e.message.slice(0,400));process.exit(1)})
