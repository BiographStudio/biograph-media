// ΚΑΝΕΝΑ ΚΟΥΜΠΙ PLAY ΣΤΟ iPHONE (24 DEC 2026). Λύση Aether 14: σταθερή φωτό από κάτω, το video φαίνεται μόνο όσο παίζει.
// patch(html,{commit,style}) → {h,n}. Το <data class="bio-pl"> μπαίνει ακριβώς πριν από κάθε <video>. Μόνο iOS, το desktop δεν αλλάζει.
module.exports=(h,o)=>{let n=0,css=o.style,miss=[];
if(h.includes('bio-pl'))return {h,n:0,miss:['already']};
const P='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@'+o.commit+'/noplay/';
const G='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@',HERO=[
[/crete-hero-m\.mp4/,G+'9c8b11b348f00b3f51ea4b4a236f197f322040f1/fix-m/crete-hero-m.jpg',G+'645175dcedb3375b9f8a9ee1502b6a6a3d729606/shared/crete-hero.jpg'],
[/zahara-hero-m\.mp4/,G+'9c8b11b348f00b3f51ea4b4a236f197f322040f1/fix-m/zahara-hero-m.jpg',G+'eda6ec4166cf894620b6f089d1978a81e43d4d8e/zahara-v5/zahara-hero.jpg'],
[/cs-hero-esp2-m/,P+'cs-hero-m.jpg',P+'cs-hero-d.jpg']];
const V=':not(#a):not(#b):not(#c):not(#d)';
const CSS=`<style>/* ΚΑΝΕΝΑ ΚΟΥΜΠΙ PLAY ΣΤΟ iPHONE (24 DEC): ΦΩΤΟ ΑΠΟ ΚΑΤΩ, VIDEO ΟΡΑΤΟ ΜΟΝΟ ΟΣΟ ΠΑΙΖΕΙ */
data.bio-pl${V}{display:none!important}
@supports (-webkit-touch-callout:none) and selector(:playing){
data.bio-pl${V}{display:block!important;position:absolute!important;inset:var(--in,0)!important;width:auto!important;height:auto!important;margin:0!important;z-index:0;pointer-events:none;background:var(--pm) var(--op,50% 50%)/cover no-repeat!important;filter:var(--fl,none)}
html body data.bio-pl+video${V}{opacity:.01!important}
html body data.bio-pl+video${V}:playing{opacity:1!important}
html body data.bio-ps+video${V}{position:relative!important}
@media(min-width:768px){data.bio-pl${V}{background-image:var(--pd,var(--pm))!important;background-position:var(--od,var(--op,50% 50%))!important}}
}</style>`;
h=h.replace(/<video\b[^>]*>(?=([\s\S]*?<\/video>))/g,(t,rest)=>{
let p=(t.match(/ poster="([^"]+)"/)||[])[1],s='';
if(p)s='--pm:url('+p+')';
else{const k=HERO.find(x=>x[0].test(rest));if(!k){miss.push(t.slice(0,80));return t}s='--pm:url('+k[1]+');--pd:url('+k[2]+')'}
const f=t.match(/--fm:([^;"]+);--fd:([^;"]+)/);if(f)s+=';--op:'+f[1]+';--od:'+f[2];
if(o.in)s+=';--in:'+o.in;
if(o.next&&p&&o.next.test(p))s+=';--fl:'+o.fl;
n++;const c=css?(css=false,CSS):'';
return c+'<data class="bio-pl'+(o.st&&o.st(p||'')?' bio-ps':'')+'" aria-hidden="true" style="'+s+'"></data>'+t});
// Titan: οι λωρίδες έχουν δικό τους σημείο εστίασης ανά πλάτος
let t=0;h=h.replace(/((?:\.bgp-to \.xkw \.w:nth-of-type\(\d\) video,?)+)\{((?:filter:[^;}]+;)?)object-position:([^;}]+)\}/g,(m,s,f,op)=>{t++;return m+s.replace(/ video/g,'')+'{--op:'+op+'}'});
return {h,n,t,miss,css:!css}};
