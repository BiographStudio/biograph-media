// h: ολόκληρο HTML του code block. Επιστρέφει το νέο.
module.exports=(h,css,imgD,imgM,logo)=>{let n=0;const r=(re,f)=>{h=h.replace(re,(...a)=>{n++;return typeof f==='function'?f(...a):f})};
r(/(<img class="full vd" src=")[^"]+/g,(m,a)=>a+imgD);r(/(<img class="full vm" src=")[^"]+/g,(m,a)=>a+imgM);
r(/sizes="\(max-width:767px\) 205px/g,'sizes="(max-width:767px) 300px');
r(/(<\/style>\s*)(<div class="bgp bgp-ae"[^>]*>)/,(m,a,b)=>a+'<style>'+css+'</style>'+b);if(logo)r(/<section class="asc alt" id="aLa">[\s\S]*?<\/section>/,()=>logo[/bgp-ae" lang="el"/.test(h)?'el':'en']);return {h,n}};
