const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [name,vp] of [['desk',{width:1440,height:900}],['phone',{width:390,height:844}]]){
 const p=await b.newPage({viewport:vp,deviceScaleFactor:1});
 await p.goto('file://'+process.cwd()+'/out/preview-local.html');await p.waitForTimeout(600);
 // reveal everything by scrolling
 const h=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<h;y+=500){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(60)}
 await p.waitForTimeout(1300);await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);
 await p.screenshot({path:`out/${name}-full.png`,fullPage:true});
 await p.screenshot({path:`out/${name}-top.png`});
 console.log(name,h);
}
await b.close();})();
