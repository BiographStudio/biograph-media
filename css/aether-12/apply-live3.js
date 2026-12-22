// Aether 22 Δεκ, 3ος γύρος: το παλιό The logo (#aLa) + το κτίριο (#aLk) αντικαθίστανται από το συνεχόμενο τοπίο (logo3.json)
module.exports=(h,P)=>{let n=0;h=h.replace(/<section class="asc alt" id="aLa">[\s\S]*?<section class="asc lxk" id="aLk">[\s\S]*?<\/section>/,()=>{n++;return P[/bgp-ae" lang="el"/.test(h)?'el':'en']});return {h,n}};
