const {chromium}=require('playwright'),fs=require('fs');
const C={
 paw:['web/paw.html','https://paw.princeton.edu/',['empty Rolex','burglary']],
 deseret91:['web/deseret91.html','https://www.deseret.com/',["best distance runner I'd ever","best distance runner","five of those","leukemia","pneumonia","bowl haircut","never forget"]],
 seattle:['web/seattle.html','https://archive.seattletimes.com/',['Good Enough','geology']],
 crimson:['web/crimson.html','https://www.thecrimson.com/',['50,000','gem']],
 univarch:['web/univarch.html','https://universityarchives.princeton.edu/',['nine months','Alexi']],
 aspen1:['web/aspen1.html','https://www.aspentimes.com/',["there in just a minute","swept up"]],
 aspen2:['web/aspen2.html','https://www.aspentimes.com/',["David Bee"]],
 aspen3:['web/aspen3.html','https://www.aspentimes.com/',["consistent thief","outlet"]],
 aspen4:['web/aspen4.html','https://www.aspentimes.com/',["1,410"]],
 denver7:['web/denver7.html','https://www.denver7.com/',["7,000"]],
 verde:['web/verde.html','https://verdemagazine.com/',["shadow of","inside out","inside-out"]],
};
const OUT={};(async()=>{const b=await chromium.launch();
for(const n of (process.argv.slice(2).length?process.argv.slice(2):Object.keys(C))){const [f,base,Q]=C[n];
 const c=await b.newContext({viewport:{width:700,height:1000},deviceScaleFactor:3,javaScriptEnabled:true});const p=await c.newPage();
 let h=fs.readFileSync(f,'utf8').replace(/<script\b[\s\S]*?<\/script>/gi,'').replace(/<iframe\b[\s\S]*?<\/iframe>/gi,'').replace(/loading="lazy"/gi,'');
 h=h.replace(/<head[^>]*>/i,m=>m+`<base href="${base}">`);
 try{await p.setContent(h,{waitUntil:'load',timeout:20000})}catch(e){}
 await p.waitForTimeout(800);
 await p.addStyleTag({content:'audio,video,[class*=share],[class*=Share],[class*=social]{display:none!important}'}).catch(()=>{});
 const r=await p.evaluate(Q=>{const N=x=>x.replace(/[\u2018\u2019`]/g,"'").replace(/[\u201c\u201d]/g,'"').replace(/[\s\u00a0]/g,' ');const T=[];let S='';const w=document.createTreeWalker(document.body,4);let t;while(t=w.nextNode()){const pe=t.parentElement.closest('script,style,noscript,title');if(pe)continue;for(let i=0;i<t.data.length;i++){const c=N(t.data[i]);if(c==' '&&S.endsWith(' '))continue;S+=c;T.push([t,i])}}
  const o={};for(const [k,q0] of Q){for(const q of q0.split('|')){let i=-1;while((i=S.indexOf(q,i+1))>=0){const g=document.createRange();g.setStart(...T[i]);const [n,j]=T[i+q.length-1];g.setEnd(n,j+1);const R=[...g.getClientRects()].filter(r=>r.width>2);if(!R.length)continue;o[k]=[Math.min(...R.map(r=>r.x)),Math.min(...R.map(r=>r.y))+scrollY,Math.max(...R.map(r=>r.right)),Math.max(...R.map(r=>r.bottom))+scrollY].map(Math.round);break}if(o[k])break}}
  return [document.documentElement.scrollHeight,o]},Object.entries(JSON.parse(fs.readFileSync('quotes.json'))).filter(e=>e[1][0]==n).map(e=>[e[0],e[1][1]]));Object.assign(OUT,r[1]);
 const ht=Math.min(r[0],6300);await p.screenshot({path:`pg/${n}.png`,fullPage:true,clip:{x:0,y:0,width:700,height:ht}});
 console.log(n,JSON.stringify(r));await c.close()}
fs.writeFileSync('qpos.json',JSON.stringify(OUT));await b.close()})()
