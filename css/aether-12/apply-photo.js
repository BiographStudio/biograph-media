// Aether 22 Δεκ: νέα φωτό στη Work, στο Next project του Titan, και video About που παίζει ξανά στο iPhone
const M='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@5108090303428b16bded5fa4740705dbf493edc3/aether-12/',D='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@f991928bf9d35a5fe8ba6bdb0b718de272519238/aether-12/ae-hero-arch-d.jpg';
module.exports={
// h = HTML του code block bio-wt "ae". Κινητό: εικόνα στη θέση του video. Desktop: το φόντο του section γίνεται η φωτό
work:(h,sec)=>{let n=0;h=h.replace(/(<div class="bio-wt" data-bio-wt="ae">)<video[\s\S]*?<\/video>(<\/div>)/,(m,a,b)=>{n++;return a+`<img src="${M}ae-work-arch-m.jpg" alt="Aether Development" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 100%">`+b+`<style>/* WORK, AETHER (22 DEC): Η ΝΕΑ ΦΩΤΟ ΣΤΗ ΘΕΣΗ ΤΟΥ VIDEO */
html body #page section[data-section-id="${sec}"] .section-background .sqs-video-background-native{background:url(${D}) 50% 70%/cover no-repeat!important}
@media (min-aspect-ratio:4/3){html body #page section[data-section-id="${sec}"] .section-background .sqs-video-background-native{background-size:130% auto!important;background-position:100% 78%!important}}
html body #page section[data-section-id="${sec}"] .section-background .sqs-video-background-native>*{display:none!important}
</style>`});return {h,n}},
// code block σελίδας Titan, #next
titan:h=>{let n=0;h=h.replace(/(<img class="ae bio-nxd" src=")[^"]+/,(m,a)=>{n++;return a+M+'ae-next-arch-type.webp'});
h=h.replace(/(<span class="bio-nxm bio-nxa">)<span class="bgp-nv"[\s\S]*?<\/span>(<img class="ae" src=")[^"]+/,(m,a,b)=>{n++;return a+b+M+'ae-next-arch-type.webp'});return {h,n}},
// σελίδα Aether: το About είναι πάλι video. Φαίνεται μόνο όσο παίζει (:playing), άρα κουμπί play δεν φαίνεται ποτέ
about:h=>{let n=0;h=h.replace(/(<\/style>\s*)(<div class="bgp bgp-ae"[^>]*>)/,(m,a,b)=>{n++;return a+`<style>/* AETHER 12.3 (22 DEC): VIDEO ABOUT ΣΤΟ IPHONE, ΟΡΑΤΟ ΜΟΝΟ ΟΣΟ ΠΑΙΖΕΙ */
@supports (-webkit-touch-callout:none){
html body .bgp-ae #film video:not(#a):not(#b):not(#c):not(#d){display:block!important;opacity:.01!important}
html body .bgp-ae #film video:not(#a):not(#b):not(#c):not(#d):playing{opacity:1!important}
.bgp-ae #film .bgp-nv>.sqs-block{z-index:1!important}.bgp-ae #film .bgp-nv>.bio-iv{z-index:0!important}}
</style>`+b});return {h,n}}};
