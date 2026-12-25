const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1536,height:730}});
await p.route('**/*',r=>r.request().url().startsWith('http://localhost')?r.continue():r.abort());
await p.goto('http://localhost:8123/'+process.argv[2]);
const g=await p.evaluate(()=>{const o={};for(const [k,s] of [['an','.anA'],['h','.hands'],['z','.gzo']]){const r=document.querySelector(s).getBoundingClientRect();o[k]=[r.top+scrollY,r.bottom+scrollY]}o.sn=[...document.querySelectorAll('.anA>.snp')].filter(e=>getComputedStyle(e).display!='none').map(e=>Math.round(e.getBoundingClientRect().top+scrollY));o.t=getComputedStyle(document.documentElement).scrollSnapType;return o});console.log(JSON.stringify(g));
await p.mouse.move(700,350);
const L=g.sn.at(-1);
for(const [n,y0,dir] of [['web τέλος ↓',L,1],['AI τέλος ↓',(process.argv[2]=='old.html'?g.z[0]+584:g.z[0]+320),1],['web αρχή ↑',g.sn[0],-1],['web αρχή ↓',g.sn[0],1],['AI αρχή ↓',g.z[0],1],['AI μπαίνω ↓',g.z[0]-400,1],['AI τέλος ↑',(process.argv[2]=='old.html'?g.z[0]+584:g.z[0]+320),-1],['web τέλος ↑',L,-1],['AI αρχή ↑',g.z[0],-1]]){await p.evaluate(y=>scrollTo(0,y),y0);await p.waitForTimeout(500);let a=await p.evaluate(()=>scrollY),o=[Math.round(a)];
for(let i=0;i<8;i++){await p.mouse.wheel(0,100*dir);await p.waitForTimeout(900);o.push(Math.round(await p.evaluate(()=>scrollY)))}console.log(n,o.join(' '))}
for(const y of [0,40,80,120,160,200,240,280,320]){await p.evaluate(y=>scrollTo(0,y),g.z[0]+y);await p.waitForTimeout(120);console.log(y,await p.evaluate(()=>{const c=getComputedStyle(document.querySelector('.gzo .six')).getPropertyValue('--z'),st=getComputedStyle(document.querySelector('.gzo .st'));return [0,1,2,3,4,5].map(i=>st.getPropertyValue('--v'+i)).join('|')+' en'+st.getPropertyValue('--en')}))}
await b.close()})()
