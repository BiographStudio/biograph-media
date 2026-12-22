// Aether 13.1: ανανέωση του συνεχόμενου τοπίου (#aLt + .lx-mid + #aLk) από το logo3.json
module.exports=(h,P)=>{let n=0;h=h.replace(/<style>\/\* AETHER 13 [\s\S]*?<section class="asc lxk" id="aLk">[\s\S]*?<\/section>/,()=>{n++;return P[/bgp-ae" lang="el"/.test(h)?'el':'en']});return {h,n}};
