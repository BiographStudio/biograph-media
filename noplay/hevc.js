// HEVC ΓΙΑ ΚΙΝΗΤΟ (25 DEC 2026). patch(html,map) → {h,n}. map: {url H.264: [url HEVC, codecs]}.
// Το H.264 μένει ακριβώς όπως είναι, ως εφεδρικό και για desktop. Το HEVC μπαίνει πρώτο, μόνο ≤767px.
module.exports=(h,map)=>{let n=0;const S=u=>`<source media="(max-width:767px)" src="${map[u][0]}" type='video/mp4; codecs="${map[u][1]}"'>`;
h=h.replace(/<video\b(?=[^>]*autoplay)([^>]*)>([\s\S]*?)<\/video>/g,(t,a,b)=>{
const m=a.match(/ src="([^"]+)"/);
if(m){if(!map[m[1]])return t;n++;return '<video'+a.replace(m[0],'')+'>'+S(m[1])+`<source src="${m[1]}" type="video/mp4"></video>`}
let hit=0;const c=b.replace(/<source\b[^>]*src="([^"]+)"[^>]*>/g,(s,u)=>{if(hit||!map[u]||b.includes(map[u][0]))return s;hit=1;return S(u)+s});
if(!hit)return t;n++;return '<video'+a+'>'+c+'</video>'});
return {h,n}};
