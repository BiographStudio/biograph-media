const {chromium}=require('playwright'),fs=require('fs');const css=fs.readFileSync('menu5.txt','utf8');
(async()=>{const b=await chromium.launch();await Promise.all(['capabilities','el-capabilities'].map(async pg=>{
const p=await b.newPage({viewport:{width:390,height:760}});await p.route('**/custom.css*',x=>x.fulfill({contentType:'text/css',headers:{'access-control-allow-origin':'*'},path:'custom-new.css'}));let r;for(let k=0;k<4;k++){r=await p.goto('https://www.studiobiograph.com/'+pg,{waitUntil:'load',timeout:30000}).catch(()=>0);if(r&&r.status()==200)break;await p.waitForTimeout(3000)}
await p.addStyleTag({content:'[class*=cookie-banner]{display:none!important}'});
await p.addStyleTag({content:css});
await p.evaluate(()=>[...document.querySelectorAll('.header-burger-btn,.burger')].find(e=>e.getBoundingClientRect().width)?.click());await p.waitForTimeout(1800);
for(const [w,h] of [[390,760],[390,664],[360,640],[820,1180],[1024,768],[1280,720],[1536,730],[1920,1080]]){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(500);
if([390,1536].includes(w)&&h!=664)await p.screenshot({path:`mn-${pg}-${w}.png`});
console.log(w+'x'+h,await p.evaluate(()=>{const o=[];const T=n=>{const w=document.createTreeWalker(n,4);let t;while(t=w.nextNode())if(t.data.trim())break;const r=document.createRange();r.selectNodeContents(t);return r.getBoundingClientRect()};for(const e of document.querySelectorAll('.header-menu-nav-item')){const a=e.querySelector('a');if(!a||getComputedStyle(e).opacity==='0'||getComputedStyle(e).display=='none')continue;const r=e.getBoundingClientRect(),t=T(a);o.push(a.textContent.trim().slice(0,8)+' x'+t.left.toFixed(1)+'-'+t.right.toFixed(0)+' y'+r.top.toFixed(1))}return o.join(' | ')}));}
// τι πατιέται στο κέντρο κάθε λέξης
await p.setViewportSize({width:390,height:760});await p.waitForTimeout(400);console.log('κλικ',await p.evaluate(()=>{const w=document.querySelector('.header-menu-nav-wrapper').getBoundingClientRect();const o=[];for(let i=0;i<5;i++)o.push(document.elementFromPoint(w.left+90,w.top+29+i*58.64)?.closest('a')?.getAttribute('href'));return o.join(' ')}));
await p.close()}));await b.close()})()
