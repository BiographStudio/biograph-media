const {chromium}=require('playwright');
(async()=>{const f=process.argv[2],jobs=JSON.parse(process.argv[3]);
const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:700},hasTouch:true,isMobile:true,deviceScaleFactor:1});
const p=await c.newPage();await p.route('**/*',r=>r.request().url().startsWith('http://localhost')?r.continue():r.abort());
await p.goto('http://localhost:8123/'+f);const s=await c.newCDPSession(p);
const g=await p.evaluate(()=>{const q=s=>document.querySelector(s).getBoundingClientRect().top+scrollY;return{A:q('.anA'),H:q('.hands'),Z:q('.gzo'),F:q('footer'),M:document.documentElement.scrollHeight-innerHeight}});
console.log(f,JSON.stringify(g));const vh=7;
for(const [n,st,d,ms] of jobs){ // d>0 = προς τα κάτω
 const y0=eval(st.replace(/([AHZF])/g,'g.$1'));await p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y0);await p.waitForTimeout(350);
 const a=await p.evaluate(()=>scrollY);const Y=d>0?600:120,k=Math.max(3,Math.round(ms/16));
 await s.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:190,y:Y}]});
 for(let i=1;i<=k;i++){await s.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:190,y:Y-d*i/k}]});await p.waitForTimeout(12)}
 await s.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 let l=-1,y;for(let i=0;i<30;i++){await p.waitForTimeout(150);y=await p.evaluate(()=>scrollY);if(y===l)break;l=y}
 console.log(n.padEnd(26),`drag ${d}px/${ms}ms`,`${((a-y0)/vh).toFixed(0)} → ${((y-a)/vh).toFixed(1)}svh`, 'step(A)',((y-g.A)/vh).toFixed(0),'(Z)',((y-g.Z)/vh).toFixed(0))}
await b.close()})()
