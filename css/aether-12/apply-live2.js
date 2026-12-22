// Aether 22 Δεκ, 2ος γύρος: λευκή γραμμή πάνω από το Mobile first + κανένα κουμπί play στο iPhone
module.exports=h=>{let n=0;const r=(re,f)=>{h=h.replace(re,(...a)=>{n++;return f(...a)})};
const CSS=`<style>/* AETHER 12.1 (22 DEC): ΛΕΥΚΗ ΓΡΑΜΜΗ ΠΑΝΩ ΑΠΟ ΤΟ MOBILE FIRST, ΚΑΝΕΝΑ ΚΟΥΜΠΙ PLAY */
.bgp-ae #aMa::after{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:#fff;z-index:6;pointer-events:none;transform-origin:50% 50%}
@keyframes aeLn{from{transform:scaleX(0)}to{transform:none}}
@supports (animation-timeline:view()){.bgp-ae #aMa::after{animation:aeLn linear both;animation-timeline:view();animation-range:cover 6% cover 56%}}
/* Το iPhone με χαμηλή μπαταρία σταματά κάθε <video> και βάζει play. Εκεί το ίδιο αρχείο παίζει σαν εικόνα (picture), ποτέ σαν video */
.bgp-ae .bio-iv{display:none}
.bgp-ae video::-webkit-media-controls,.bgp-ae video::-webkit-media-controls-start-playback-button{display:none!important;-webkit-appearance:none;opacity:0}
@supports (-webkit-touch-callout:none){
html body .bgp-ae video:not(#a):not(#b):not(#c):not(#d){display:none!important}
.bgp-ae .bio-iv{display:block!important;position:absolute!important;inset:0!important;width:100%!important;height:100%!important;background:var(--pm) 50%/cover no-repeat;pointer-events:none}
.bgp-ae .bio-iv img:not(#a):not(#b):not(#c):not(#d){display:block!important;position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover!important;transform:none!important;border-radius:0!important}
html body:not(#a):not(#b):not(#c):not(#d) #page .bgp-ae #next .bgp-nv{background-image:none!important}.bgp-ae .bgp-nv .bio-iv{background-image:var(--nvp)}
html body .bgp-ae #next .bio-iv{-webkit-clip-path:inset(2px 1px)!important;clip-path:inset(2px 1px)!important}
@media (min-width:768px){.bgp-ae .lxk .bio-iv{background-image:var(--pd)}}}
</style>`;
r(/(<\/style>\s*)(<div class="bgp bgp-ae"[^>]*>)/,(m,a,b)=>a+CSS+b);
const pic=(v,p)=>`<picture class="bio-iv" aria-hidden="true"><source type="video/mp4" srcset="${v}"><img src="${p}" alt="" loading="lazy"></picture>`;
// videos μέσα σε bgp-nv (τελευταίο web visual, next project): το picture μπαίνει αμέσως μετά το block του video
r(/(<div class="bgp-nv[^>]*>)(<div class="sqs-block sqs-block-video"[\s\S]*?<video src="([^"]+)" poster="([^"]+)"[^>]*><\/video>(?:<\/div>){8})/g,(m,a,b,v,p)=>a+b+pic(v,p));
// κτίριο: ένα αρχείο ανά πλάτος
r(/<video class="lx-vd d" src="([^"]+)" poster="([^"]+)"[^>]*><\/video><video class="lx-vd m" src="([^"]+)" poster="([^"]+)"[^>]*><\/video>/,(m,vd,pd,vm,pm)=>m+`<picture class="bio-iv" aria-hidden="true" style="--pd:url(${pd});--pm:url(${pm})"><source media="(min-width:768px)" type="video/mp4" srcset="${vd}"><source type="video/mp4" srcset="${vm}"><source media="(min-width:768px)" srcset="${pd}"><img src="${pm}" alt="" loading="lazy"></picture>`);
return {h,n}};
