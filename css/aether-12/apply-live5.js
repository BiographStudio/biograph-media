// Aether 14: χωρίς μαύρισμα στο iPhone (σταθερή φωτό + video μόνο όσο παίζει), νέο .lx-mid, χωρίς το μπλε section (#aR2)
module.exports=(h,P)=>{const n=[0,0,0,0,0,0];
h=h.replace(/<style>\/\* AETHER 13 [\s\S]*?<section class="asc lxk" id="aLk">[\s\S]*?<\/section>/,()=>{n[0]++;return P[/bgp-ae" lang="el"/.test(h)?'el':'en']});
h=h.replace(/<section class="asc aR" id="aR2">[\s\S]*?<\/section>\s*/,()=>{n[1]++;return ''});
h=h.replace(/(<picture class="bio-iv" aria-hidden="true">)<source type="video\/mp4" srcset="[^"]*">/g,(m,a)=>{n[2]++;return a});
h=h.replace(/<style>\/\* AETHER 12\.3 [\s\S]*?<\/style>/,m=>{n[3]++;return m.replaceAll('.bgp-ae #film ','.bgp-ae :is(#film,#next) ')});
// τα μπλε στοιχεία της σελίδας (χάρτης, σημειώσεις Mobile first, hover) στην τερακότα του logo
h=h.replace(/#1f51ff/gi,()=>{n[4]++;return '#c8481e'}).replace(/rgba\(31,\s*81,\s*255/g,()=>{n[5]++;return 'rgba(200,72,30'});
return {h,n,ok:n.slice(0,4).join()==='1,1,2,1'&&n[4]>=4&&n[5]>=5}};
