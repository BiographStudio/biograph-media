const postcss=require('/tmp/s/lh/node_modules/postcss');const fs=require('fs');
const less=process.argv[3]=='less'?require('/tmp/s/lh/node_modules/postcss-less'):null;
const src=fs.readFileSync(process.argv[2],'utf8');
const root=less?less.parse(src):postcss.parse(src);
// page groups by required token
const G={zahara:['6af4c1ca4945ca6cf249e8ea','6b113d64727bc93e63b93046'],cs:['6afae8fc7e951621a3e13787','6b113d9b5549646be23ee57c']};
const cls={nk:'nk',fs:'fs',to:'to',cc:'cc',ae:'ae'};
// strip :not(...) content, then a selector is page-scoped if it REQUIRES tokens of exactly known pages
const noNot=s=>{let o='',i=0;while(i<s.length){if(s.startsWith(':not(',i)){let d=1,k=i+5;while(d&&k<s.length){if(s[k]=='(')d++;if(s[k]==')')d--;k++}i=k}else o+=s[i++]}return o};
const scope=sel=>{const s=noNot(sel);const r=new Set();
 // #collection-ID alone or :is(#collection-..,..)
 const m=[...s.matchAll(/:is\(((?:\s*#collection-[0-9a-f]{24}\s*,?)+)\)|#collection-([0-9a-f]{24})/g)];
 for(const x of m){const ids=x[1]?x[1].match(/[0-9a-f]{24}/g):[x[2]];const g=new Set(ids.map(id=>Object.keys(G).find(k=>G[k].includes(id))||'?'));if(g.has('?'))return null;return [...g].sort().join('+')}
 const b=[...s.matchAll(/\.bgp-([a-z]{2})\b/g)].map(x=>x[1]);
 if(b.length){const i=s.search(/:is\([^)]*\.bgp-/);if(i>=0)return null;const u=[...new Set(b)];if(u.length==1&&cls[u[0]])return u[0]}
 return null};
const out={};const put=(k,n)=>{(out[k]=out[k]||[]).push(n)};
const handle=(cont,wrap)=>{for(const n of [...cont.nodes||[]]){
 if(n.type=='atrule'&&/^(media|supports|container)$/.test(n.name)){handle(n,x=>wrap(`@${n.name} ${n.params}{${x}}`));if(!n.nodes.some(c=>c.type!='comment'))n.remove();continue}
 if(n.type!='rule')continue;
 const ss=n.selectors.map(scope);if(ss.some(x=>!x))continue;const u=[...new Set(ss.flatMap(x=>x.split('+')))].sort();
 const txt=n.toString();for(const k of u)put(k,wrap(txt));n.remove()}};
handle(root,x=>x);
module.exports={root,out};
if(require.main===module){const zl=require('zlib');const rest=less?root.toString(less.stringify||undefined):root.toString();console.log('rest',rest.length,zl.gzipSync(rest).length,'src',src.length,zl.gzipSync(src).length);for(const k in out){const t=out[k].join('\n');console.log(k,out[k].length,t.length,zl.gzipSync(t).length)}
fs.writeFileSync(process.argv[4]||'/dev/null',rest);fs.writeFileSync((process.argv[4]||'/tmp/s/x')+'.json',JSON.stringify(out))}
