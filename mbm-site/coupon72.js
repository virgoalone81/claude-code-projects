<!-- MBM COUPON 72H START -->
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700&family=Montserrat:wght@500;700;800&display=swap" rel="stylesheet">
<style>
.mbm-tick{position:relative;z-index:50;background:#08080A;color:#F7F1E2;border-bottom:1px solid rgba(212,175,55,.35);font-family:Montserrat,Arial,sans-serif;text-align:center;overflow:hidden}
.mbm-tape{border-bottom:1px solid rgba(212,175,55,.22);background:linear-gradient(90deg,#0F0C07,#17130C,#0F0C07);overflow:hidden;white-space:nowrap}
.mbm-tape-in{display:inline-block;padding:9px 0;animation:mbmTape 38s linear infinite;font-size:11px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#CFC5AB}
.mbm-tape-in span{margin:0 18px}.mbm-tape-in b{color:#D4AF37;font-weight:800}.mbm-tape-in i{font-style:normal;color:#B8923D}
@keyframes mbmTape{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.mbm-tmain{padding:22px 16px 24px;background:radial-gradient(700px 220px at 50% 0,rgba(212,175,55,.16),transparent 70%)}
.mbm-tlabel{margin:0 0 6px;font-size:11.5px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:#D4AF37}
.mbm-tprice{margin:0 0 14px;font-family:Fraunces,Georgia,serif;font-weight:700;font-size:clamp(40px,6vw,58px);line-height:1;background:linear-gradient(100deg,#B8923D,#F3E2A6 45%,#D4AF37 70%,#B8923D);-webkit-background-clip:text;background-clip:text;color:transparent}
.mbm-tprice s{font-size:.42em;color:#7A7059;-webkit-text-fill-color:#7A7059;vertical-align:middle;margin-left:6px}
.mbm-tiles{display:inline-flex;align-items:flex-start;gap:8px}
.mbm-tiles>div{display:flex;flex-direction:column;align-items:center;gap:6px}
.mbm-tiles b{position:relative;display:block;min-width:1.55em;padding:.16em .14em;border-radius:6px;background:linear-gradient(180deg,#221C12 0%,#17130C 49%,#0C0A06 51%,#15110A 100%);border:1px solid rgba(212,175,55,.45);box-shadow:0 12px 26px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.05);font-weight:800;font-size:clamp(30px,6.4vw,52px);line-height:1.05;color:#F3E2A6;font-variant-numeric:tabular-nums;letter-spacing:.02em}
.mbm-tiles b:after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(0,0,0,.65)}
.mbm-tiles i{font-style:normal;font-size:10px;font-weight:700;letter-spacing:.26em;text-transform:uppercase;color:#98917E}
.mbm-tiles>span{font-weight:800;font-size:clamp(26px,5vw,42px);color:#B8923D;line-height:1.3}
.mbm-tend{margin:14px 0 0;font-size:13px;color:#CFC5AB}.mbm-tend b{color:#F7F1E2}
@media (max-width:520px){.mbm-tiles{gap:5px}.mbm-tiles i{font-size:9px;letter-spacing:.18em}}
@media (prefers-reduced-motion:reduce){.mbm-tape-in{animation:none}}
</style>
<script>(function(){
var END=Date.UTC(2026,11,16,23,10,0),CODE='GHP97';
if(Date.now()>=END)return;
var m=location.search.match(/[?&]coupon=([A-Za-z0-9_-]+)/i);var code=m?m[1].toUpperCase():CODE;if(code!==CODE)return;
function p(n){return(n<10?'0':'')+n}
function ticker(){if(document.querySelector('.mbm-tick'))return;var old=document.getElementById('ghpTicker');if(old)old.style.display='none';
var item='<span><b>$97 for 72 hours</b></span><i>&#9670;</i><span>Get Heard and Paid minicourse</span><i>&#9670;</i><span>7 modules, open day one</span><i>&#9670;</i><span>HOT BEATS Vol. X inside Module 3</span><i>&#9670;</i><span>One payment &middot; Yours to keep</span><i>&#9670;</i><span>Back to $247 Wed, Dec 16, 6:10 PM ET</span><i>&#9670;</i>';
var d=document.createElement('div');d.className='mbm-tick';
d.innerHTML='<div class="mbm-tape" aria-hidden="true"><div class="mbm-tape-in">'+item+item+item+item+'</div></div><div class="mbm-tmain"><p class="mbm-tlabel">Get Heard and Paid &middot; 72 hours only</p><p class="mbm-tprice">$97 <s>$247</s></p><div class="mbm-tiles" role="timer" aria-live="off"><div><b data-u="d">00</b><i>Days</i></div><span>:</span><div><b data-u="h">00</b><i>Hrs</i></div><span>:</span><div><b data-u="m">00</b><i>Min</i></div><span>:</span><div><b data-u="s">00</b><i>Sec</i></div></div><p class="mbm-tend">Back to <b>$247</b> on Wednesday, Dec 16, at 6:10 PM Eastern.</p></div>';
document.body.insertBefore(d,document.body.firstChild);
var u={};['d','h','m','s'].forEach(function(k){u[k]=d.querySelector('[data-u="'+k+'"]')});
(function tick(){var s=Math.max(0,Math.floor((END-Date.now())/1000));if(s<=0){location.reload();return}
u.d.textContent=p(Math.floor(s/86400));u.h.textContent=p(Math.floor(s%86400/3600));u.m.textContent=p(Math.floor(s%3600/60));u.s.textContent=p(s%60);setTimeout(tick,1000)})()}
/* show $97 where the page states today's price */
function prices(){var t=document.querySelectorAll('.tk-price');for(var i=0;i<t.length;i++)t[i].innerHTML='$97 <s style="font-size:.42em;opacity:.55;vertical-align:middle">$247</s>';
var dp=document.querySelectorAll('[data-price]');for(var q=0;q<dp.length;q++)dp[q].textContent='$97';
var l=document.querySelectorAll('.tk-label');for(var j=0;j<l.length;j++)l[j].textContent='Get Heard and Paid · Your price for 72 hours';
var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null),n,list=[];while(n=w.nextNode()){if(n.parentNode&&/^(SCRIPT|STYLE)$/.test(n.parentNode.nodeName))continue;if(n.nodeValue.indexOf('$247')>-1&&!(n.parentNode.closest&&n.parentNode.closest('.mbm-tick,[id^="offerprice"],[id^="offer-price"]')))list.push(n)}
list.forEach(function(x){x.nodeValue=x.nodeValue.replace(/\$247(,? one time)/g,'$$97$1').replace(/costs \$247/g,'is $$97 for 72 hours').replace(/payment of \$247/g,'payment of $$97').replace(/for \$247/g,'for $$97')})}
/* every link to the checkout carries the code */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="get-heard-and-paid-97"]');if(!a||/[?&]coupon=/.test(a.href))return;a.href=a.href+(a.href.indexOf('?')<0?'?':'&')+'coupon='+code},true);
/* checkout: type the code into the coupon box and press Apply */
var tries=0;function apply(){var i=document.querySelector('[id^="coupon-"] input'),b=document.querySelector('[id^="coupon-"] button');if(!i||!b){if(tries++<120)setTimeout(apply,150);return}
if(i.value.toUpperCase()===code)return;var s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;s.call(i,code);i.dispatchEvent(new Event('input',{bubbles:true}));setTimeout(function(){b.click()},250)}
function go(){ticker();prices();setTimeout(prices,1500);setTimeout(prices,4000);if(/get-heard-and-paid-97/.test(location.pathname))apply()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>
<!-- MBM COUPON 72H END -->
