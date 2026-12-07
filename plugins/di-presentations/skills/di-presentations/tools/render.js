const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({deviceScaleFactor:8});
 fs.mkdirSync('png',{recursive:true});
 for (const f of JSON.parse(fs.readFileSync('jobs.json'))) {
  const svg=fs.readFileSync(f,'utf8'); const m=svg.match(/width="([\d.]+)" height="([\d.]+)"/);
  await p.setViewportSize({width:Math.ceil(+m[1]), height:Math.ceil(+m[2])});
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  await p.locator('svg').screenshot({path:'png/'+path.basename(f,'.svg')+'.png', omitBackground:true});
 } await b.close(); })();
