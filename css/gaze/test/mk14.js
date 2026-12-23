const fs=require('fs'),D='/home/user/biograph-media/css/gaze/live/',p=require(D+'apply12.js');const L=s=>s.replace(/https:\/\/cdn[^"]*?\/gaze\//g,'med/gaze/');
for(const l of["en","el"]){
const g=L(fs.readFileSync(D+`v14-page-${l}.txt`,'utf8'));const o=fs.readFileSync(`page-${l}.html`,'utf8');const i=o.indexOf('<div id=page>')+13;fs.writeFileSync(`p14-${l}.html`,o.slice(0,i)+g+'</div></body></html>')}
