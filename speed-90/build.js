const fs=require('fs');process.argv[2]='all/custom.css';process.argv[3]='css';
const {root,out}=require('./split.js');
const P={zahara:'zahara',cs:'coffee-science',nk:'nikol-pilates',fs:'food-style',to:'titan-office',ae:'aether-development',cc:'the-crete-collection'};
const html={};for(const f of fs.readdirSync('all'))if(f.endsWith('.html'))html[f.slice(0,-5)]=fs.readFileSync('all/'+f,'utf8');
const ref=(t,k)=>new RegExp('(?<![\\w-])'+k.replace(/[-]/g,'\\-')+'(?![\\w-])').test(t);
const kfs=[];root.walkAtRules('keyframes',n=>{kfs.push(n)});
const restNoK=(()=>{const c=root.clone();c.walkAtRules('keyframes',n=>{n.remove()});return c.toString()})();
const mine=new Set(Object.values(P).flatMap(x=>[x,'el-'+x]));
const others=Object.keys(html).filter(k=>!mine.has(k)).map(k=>html[k]).join('\n');
const moved={};for(const k in P)moved[k]=(out[k]||[]).join('\n');
const add={};let kept=0;const movedNames=[];
for(const n of kfs){const name=n.params.trim();if(ref(restNoK,name)||ref(others,name)){kept++;continue}
 let used=false;for(const k in P){if(ref(moved[k],name)||ref(html[P[k]],name)||ref(html['el-'+P[k]]||'',name)){(add[k]=add[k]||[]).push(n.toString());used=true}}
 movedNames.push(name);n.remove()}
fs.mkdirSync('cand',{recursive:true});fs.mkdirSync('moved',{recursive:true});
fs.writeFileSync('moved/rest.css',root.toString());fs.writeFileSync('moved/keyframes.json',JSON.stringify(movedNames));
for(const k in P)fs.writeFileSync('moved/'+k+'.css',(add[k]||[]).join('\n')+'\n'+moved[k]);
for(const p in html){let h=html[p].replace(/href="[^"]*custom\.css"/,'href="/real-rest.css"');const k=Object.keys(P).find(k=>P[k]==p||'el-'+P[k]==p);
 if(k){const i=h.indexOf('class="sqs-code-container"'),j=h.indexOf('<style',i),e=h.indexOf('>',j)+1;const css=fs.readFileSync('moved/'+k+'.css','utf8');h=h.slice(0,e)+'\n'+css+'\n'+h.slice(e);if(j-i>1200)console.log('NOTE style far',p,j-i)}
 fs.writeFileSync('cand/'+p+'.html',h)}
fs.copyFileSync('moved/rest.css','cand/rest.css');
for(const f of fs.readdirSync('moved'))console.log(f,fs.statSync('moved/'+f).size);console.log('kf kept',kept,'moved',movedNames.length)
