const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://'+process.cwd()+'/out/preview-local.html');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const W=document.documentElement.clientWidth;const out=[];document.querySelectorAll('body *').forEach(e=>{const R=e.getBoundingClientRect();if(R.right>W+1&&R.width>0){out.push(e.tagName+'.'+(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+' r='+Math.round(R.right))}});return {W,sw:document.documentElement.scrollWidth,out:out.slice(0,15)}});
console.log(JSON.stringify(r));await b.close()})();
