// ΤΑΧΥΤΗΤΑ (25 DEC 2026): βγάζει από το Custom CSS (LESS) τους κανόνες που ισχύουν μόνο σε μία σελίδα project. Τρέχει σε Node και στον browser.
// cut(src, dropKeyframes) -> {rest, n}. Σχόλια, @font-face, @property και ό,τι δεν είναι σίγουρα μιας σελίδας μένουν στη θέση τους.
function cut(src,dropKf){
const G={'6af4c1ca4945ca6cf249e8ea':'zahara','6b113d64727bc93e63b93046':'zahara','6afae8fc7e951621a3e13787':'cs','6b113d9b5549646be23ee57c':'cs'};const cls=['nk','fs','to','cc','ae'];const drop=new Set(dropKf);let n=0;
const noNot=s=>{let o='',i=0;while(i<s.length){if(s.startsWith(':not(',i)){let d=1,k=i+5;while(d&&k<s.length){if(s[k]=='(')d++;if(s[k]==')')d--;k++}i=k}else o+=s[i++]}return o};
const scope=sel=>{const s=noNot(sel);const m=[...s.matchAll(/:is\(((?:\s*#collection-[0-9a-f]{24}\s*,?)+)\)|#collection-([0-9a-f]{24})/g)];for(const x of m){const ids=x[1]?x[1].match(/[0-9a-f]{24}/g):[x[2]];return ids.every(i=>G[i])}
const b=[...s.matchAll(/\.bgp-([a-z]{2})\b/g)].map(x=>x[1]);if(b.length){if(/:is\([^)]*\.bgp-/.test(s))return false;const u=[...new Set(b)];return u.length==1&&cls.includes(u[0])}return false};
const splitSel=s=>{const r=[];let d=0,q='',c='';for(const ch of s){if(q){c+=ch;if(ch==q)q='';continue}if(ch=='"'||ch=="'"){q=ch;c+=ch;continue}if(ch=='('||ch=='[')d++;if(ch==')'||ch==']')d--;if(ch==','&&!d){r.push(c);c=''}else c+=ch}r.push(c);return r};
const skip=(s,i)=>{const c=s[i];if(c=='/'&&s[i+1]=='*'){const e=s.indexOf('*/',i+2);return e<0?s.length:e+2}if(c=='/'&&s[i+1]=='/'){const e=s.indexOf('\n',i);return e<0?s.length:e}if(c=='"'||c=="'"){let k=i+1;while(k<s.length&&s[k]!=c){if(s[k]=='\\')k++;k++}return k+1}if(c=='u'&&/^url\(\s*[^"'\s]/.test(s.slice(i,i+12))){const e=s.indexOf(')',i);return e+1}return i};
const run=(s)=>{let out='',i=0,hs=0;let head='';while(i<s.length){const j=skip(s,i);if(j!=i){const t=s.slice(i,j);if(t.startsWith('/')){if(head.trim()==''){out+=head+t;head=''}else head+=''}else head+=t;i=j;continue}
const c=s[i];if(c==';'){out+=head+c;head='';i++;continue}if(c=='{'){if(head.endsWith('@')||head.endsWith('#')){const e=s.indexOf('}',i);head+=s.slice(i,e+1);i=e+1;continue}
let d=1,k=i+1;while(k<s.length&&d){const z=skip(s,k);if(z!=k){k=z;continue}if(s[k]=='{')d++;else if(s[k]=='}')d--;k++}
const body=s.slice(i+1,k-1),h=head.trim(),lead=head.slice(0,head.length-head.trimStart().length);let km;
if(/^@(media|supports|container)\b/.test(h)){const b=run(body);const bare=b.replace(/\/\*[\s\S]*?\*\/|\/\/[^\n]*/g,'').trim();if(bare)out+=head+'{'+b+'}';else if(!body.trim())out+=head+'{'+b+'}'}
else if(km=h.match(/^@keyframes\s+([\w-]+)$/)){if(drop.has(km[1]))n++;else out+=head+'{'+body+'}'}
else if(h[0]!='@'&&splitSel(h).every(x=>scope(x)))n++;
else out+=head+'{'+body+'}';head='';i=k;continue}
head+=c;i++}return out+head};
return {rest:run(src),n}}
if(typeof module!=='undefined')module.exports=cut;
