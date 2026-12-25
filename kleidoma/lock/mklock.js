const fs=require('fs');const {LessCompiler}=require('./sq/node_modules/@squarespace/less-ts');
const V='body:is(#collection-6afae8fc7e951621a3e13787,#collection-6b113d9b5549646be23ee57c) .page-section:is([data-section-id$=\'f003\'],[data-section-id=\'6b113d9b5549646be23ee588\']) .fe-block:is([class*=\'1903v0\'],[class*=\'1903i0\'],.fe-block-f12e9a054333efbfd88a,.fe-block-0baab84901f6d782f4ad,.fe-block-7fb3bedfd6d01114894c,.fe-block-44bc324e195b3db4035f,.fe-block-f8a5b7c50a342e456b2b,.fe-block-8d70a6224e18c51cbb5b)';
const raw=fs.readFileSync('lock.css','utf8').replaceAll('CSVIS',V).replace(/\n/g,'');if(raw.includes('"'))throw 'εισαγωγικά';
const less=`

/* =====================================================================
   ΚΛΕΙΔΩΜΑ: ΕΓΚΕΚΡΙΜΕΝΕΣ ΤΙΜΕΣ (25 DEC). ΜΕΝΕΙ ΠΑΝΤΑ ΤΕΛΕΥΤΑΙΟ.
   Το @layer lock νικά κάθε άλλο !important. Για αλλαγή εγκεκριμένης τιμής:
   αλλάζεις ΤΗΝ ΤΙΜΗ ΕΔΩ, ποτέ νέο block. Πηγή: project files, kleidoma/check/lock.css
   Αφαίρεση: σβήνεις από εδώ ως το ΤΕΛΟΣ ΚΛΕΙΔΩΜΑ.
   ===================================================================== */
.bio-lock{--l:~"0}@layer lock{${raw}}.bio-lock{--l:0"}
/* ΤΕΛΟΣ ΚΛΕΙΔΩΜΑ */
`;
fs.writeFileSync('lock.less',less);const r=new LessCompiler({compress:true}).compile('.a{color:red}'+less);if(r.errors.length)throw r.errors;
const exp=`.bio-lock{--l:0}@layer lock{${raw}}.bio-lock{--l:0}`;console.log('ίδιο με το αναμενόμενο:',r.css.includes(exp),r.css.length);fs.writeFileSync('cand.css',fs.readFileSync('cur.css','utf8')+exp);
const N=':not(#z1)'.repeat(14),brk=`html body${N} .header .header-menu{height:48px!important;bottom:auto!important}html body${N} #page .frame i{height:300px!important}html body${N} .fe-block[class*="1903v0"]{height:300px!important}html body${N} #page :is(.hb .colo .val,.bio-hb .v){max-width:none!important;width:350px!important}html body${N} #page .cta{height:60px!important;font-size:20px!important}html body${N} #page .nxk{font-size:60px!important}html body${N} #page h1{margin-left:30px!important}html body${N} .header .header-title-text a{width:60px!important;margin:9px!important}html body${N} #page #brief .lead{font-size:50px!important}`;
fs.writeFileSync('broken.css',fs.readFileSync('cur.css','utf8')+brk);fs.writeFileSync('brokenlock.css',fs.readFileSync('cand.css','utf8')+brk);
