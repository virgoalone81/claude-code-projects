(async (pid)=>{
const v=await (await fetch('/dashboard/editor/api/page/'+pid+'/edit')).json();const p=v.page;const raw=typeof p.content==='string'?p.content:JSON.stringify(p.content);const c=JSON.parse(raw);const E=c.entities;
const body=Object.values(E).find(e=>e.type==='Body');const out=[];
const walk=id=>{const e=E[id];if(!e)return;
 if(e.type==='RawHtml')out.push(String(e.html||''));
 else if(['Body','Section','Row','Column'].includes(e.type)){(e.childIds||[]).forEach(walk);return}
 else { const t=(e.text||e.html||'');out.push('<div style="border:2px dashed #e33;margin:8px auto;max-width:700px;padding:10px;font:14px sans-serif;background:#fff;color:#111">['+e.type+'] '+String(t).replace(/<[^>]+>/g,' ').slice(0,160)+'</div>');}
 (e.childIds||[]).forEach(walk)};
walk(body.id);
const head=(c.tracking&&c.tracking.headerCode)||'';
document.open();document.write('<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">'+head+'</head><body style="margin:0">'+out.join('\n')+'</body></html>');document.close();
return 'rendered '+out.length;
})
