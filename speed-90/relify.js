// ΤΑΧΥΤΗΤΑ (25 DEC): μεγάλα paths χαρτών από απόλυτες σε σχετικές συντεταγμένες. Ίδια ακριβώς σημεία, περίπου τα μισά bytes.
(function(g){
const num=s=>s.match(/-?(?:\d+\.?\d*|\.\d+)/g).map(Number);
const D=10,f=n=>{let s=String(n/D);return s.replace(/^(-?)0\./,'$1.')};
function rel(d){if(/[^MLZ\d\s,.\-]/.test(d))return null;const c=d.match(/[MLZ][^MLZ]*/g);let x=0,y=0,sx=0,sy=0,o='',last='';
for(const t of c){if(t[0]=='Z'){o+='z';x=sx;y=sy;last='';continue}const n=num(t);for(let i=0;i<n.length;i+=2){const X=Math.round(n[i]*D),Y=Math.round(n[i+1]*D);if(Math.abs(X-n[i]*D)>1e-6||Math.abs(Y-n[i+1]*D)>1e-6)return null;
if(t[0]=='M'&&i==0){o+='M'+f(X)+(Y<0?'':',')+f(Y);sx=X;sy=Y;last='M'}else{const a=f(X-x),b=f(Y-y);o+=(last=='l'?(a[0]=='-'?'':' '):'l')+a+(b[0]=='-'?'':' ')+b;last='l'}x=X;y=Y}}return o}
function pts(d){const c=d.match(/[MLlz Z][^MLlzZ]*/g),o=[];let x=0,y=0,sx=0,sy=0;for(const t of c){if(/[zZ]/.test(t[0])){o.push('z');x=sx;y=sy;continue}const n=num(t);for(let i=0;i<n.length;i+=2){if(t[0]=='l'){x+=Math.round(n[i]*D);y+=Math.round(n[i+1]*D)}else{x=Math.round(n[i]*D);y=Math.round(n[i+1]*D);if(t[0]=='M'&&i==0){sx=x;sy=y;o.push('m')}}o.push(x+','+y)}}return o.join(' ')}
function run(h){let k=0,skip=0;const r=h.replace(/(<path\b[^>]*? d=")([^"]{1500,})"/g,(m,a,d)=>{const q=rel(d);if(!q||pts(q)!==pts(d)||q.length>=d.length){skip++;return m}k++;return a+q+'"'});return {h:r,k,skip}}
g.relify={rel,pts,run}})(typeof window!=='undefined'?window:globalThis);
