// node fr.js από έως αρχή τέλος βήμα tag
const {chromium}=require('playwright');(async()=>{const [,,a,z,t0,t1,tag,f='p13-el.html',W='390',H='760']=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});await p.goto('http://localhost:8123/'+f);await p.waitForTimeout(1200);const s=await p.context().newCDPSession(p);
const T=await p.evaluate(()=>[...document.querySelectorAll('.gzf>.s')].map(e=>e.offsetTop));await p.evaluate(y=>scrollTo(0,y),T[+a]);await p.waitForTimeout(6500);
const fr=[];s.on('Page.screencastFrame',e=>{fr.push([e.metadata.timestamp,e.data]);s.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});await s.send('Page.startScreencast',{format:'jpeg',quality:60,maxWidth:300,maxHeight:400});
const n=await p.evaluate(y=>{scrollTo(0,y);return Date.now()/1000},T[+z]);await p.waitForTimeout(+t1*1000+300);await s.send('Page.stopScreencast');
const fs=require('fs');let k=0;for(let i=0;i<20;i++){const t=n+ +t0+(t1-t0)*i/19;let q=fr[0];for(const x of fr)if(x[0]<=t)q=x;fs.writeFileSync(`q/${tag}${String(i).padStart(2,'0')}.jpg`,Buffer.from(q[1],'base64'))}console.log(tag,fr.length);await b.close()})()
