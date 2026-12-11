const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [name,vp] of [['live-phone',{width:390,height:844,dsf:2}],['live-desk',{width:1440,height:900,dsf:1}]]){
 const p=await b.newPage({viewport:{width:vp.width,height:vp.height},deviceScaleFactor:vp.dsf});
 try{await p.goto('https://www.musicbizmanifesto.com/?v=c'+Date.now(),{waitUntil:'networkidle',timeout:45000});}catch(e){console.log('goto',String(e).slice(0,120))}
 await p.waitForTimeout(2500);
 await p.screenshot({path:`out/${name}-top.png`});
 const h=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<h;y+=400){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(80)}
 await p.waitForTimeout(1500);await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(400);
 await p.screenshot({path:`out/${name}-full.png`,fullPage:true});
 const sw=await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth, !!document.querySelector('.mb-top'), getComputedStyle(document.querySelector('.mb-h1')).fontFamily.slice(0,40)]);
 console.log(name,h,JSON.stringify(sw));
}
await b.close();})();
