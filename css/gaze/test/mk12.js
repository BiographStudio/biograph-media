const fs=require('fs'),D='/home/user/biograph-media/css/gaze/live/',p=require(D+'apply12.js');const L=s=>s.replace(/https:\/\/cdn[^"]*?\/gaze\//g,'med/gaze/');
for(const l of['en','el']){const c=L(fs.readFileSync(D+`v12-cap-${l}.txt`,'utf8'));fs.writeFileSync(`c12-${l}.html`,p(fs.readFileSync(`v11c-${l}.html`,'utf8'),c));
const g=L(fs.readFileSync(D+`v12-page-${l}.txt`,'utf8'));const o=fs.readFileSync(`page-${l}.html`,'utf8');const i=o.indexOf('<div id=page>')+13;fs.writeFileSync(`p12-${l}.html`,o.slice(0,i)+g+'</div></body></html>')}
