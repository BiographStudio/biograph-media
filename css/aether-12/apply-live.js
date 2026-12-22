// Aether live 22 Δεκ: hero, mobile first, κτίριο ΜΕΤΑ το υπάρχον The logo (#aLa). h = HTML του code block
module.exports=(h,P,imgD,imgM)=>{let n=0;const r=(re,f)=>{h=h.replace(re,(...a)=>{n++;return typeof f==='function'?f(...a):f})};
r(/(<img class="full vd" src=")[^"]+/g,(m,a)=>a+imgD);r(/(<img class="full vm" src=")[^"]+/g,(m,a)=>a+imgM);
r(/sizes="\(max-width:767px\) 205px/g,'sizes="(max-width:767px) 300px');
r(/(<\/style>\s*)(<div class="bgp bgp-ae"[^>]*>)/,(m,a,b)=>a+'<style>'+P.css+'</style>'+b);
r(/<section class="asc alt" id="aLa">[\s\S]*?<\/section>/,m=>m+P[/bgp-ae" lang="el"/.test(h)?'el':'en']);return {h,n}};
