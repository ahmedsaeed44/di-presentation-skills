const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1920,height:1080}});
 for (const n of JSON.parse(fs.readFileSync('jobs.json'))) { await p.goto('file://'+process.cwd()+'/'+n+'.html'); await p.screenshot({path:n+'.jpg',type:'jpeg',quality:90}); }
 await b.close(); })();
