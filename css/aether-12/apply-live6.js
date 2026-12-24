// Aether 15: οριζόντια γραμμή με φως ανάμεσα στην ιδέα και την εφαρμογή (ανανέωση του μπλοκ από το logo3.json)
module.exports=(h,P)=>{let n=0;h=h.replace(/<style>\/\* AETHER 13 [\s\S]*?<section class="asc lxk" id="aLk">[\s\S]*?<\/section>/,()=>{n++;return P[/bgp-ae" lang="el"/.test(h)?'el':'en']});return {h,n:[n],ok:n===1}};
