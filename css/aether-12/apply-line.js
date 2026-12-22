// Aether 22 Δεκ: η γκρι γραμμή κάτω από το Actions ήταν η σκιά του κινητού, κομμένη στο τέλος του section. Δίνεται χώρος κάτω ώστε να σβήνει φυσικά
module.exports=h=>{let n=0;h=h.replace(/(<\/style>\s*)(<div class="bgp bgp-ae"[^>]*>)/,(m,a,b)=>{n++;return a+`<style>/* AETHER 12.2 (22 DEC): MOBILE FIRST ΑΝΟΙΧΤΟ, ΧΩΡΟΣ ΓΙΑ ΤΗ ΣΚΙΑ ΚΑΤΩ ΑΠΟ ΤΟ ACTIONS */
.bgp-ae #aMc{--sx:72px;height:calc(320svh + var(--sx))}.bgp-ae #aMc .ast{height:calc(100svh + var(--sx))}
@media (max-width:767px){.bgp-ae #aMc{--sx:88px}}</style>`+b});return {h,n}};
