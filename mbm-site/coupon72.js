<!-- MBM COUPON 72H START -->
<style>.mbm-cbar{position:relative;z-index:50;background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%);color:#231A03;text-align:center;font:700 14px/1.45 Montserrat,Arial,sans-serif;letter-spacing:.02em;padding:12px 16px}.mbm-cbar b{font-weight:800}.mbm-cbar s{opacity:.7}.mbm-cbar span{display:inline-block;margin-left:8px;font-variant-numeric:tabular-nums;font-weight:800}</style>
<script>(function(){
var END=Date.UTC(2026,11,16,23,10,0);
var m=location.search.match(/[?&]coupon=([A-Za-z0-9_-]+)/i);if(!m)return;var code=m[1].toUpperCase();if(code!=='GHP97'||Date.now()>=END)return;
function bar(){if(document.querySelector('.mbm-cbar'))return;var d=document.createElement('div');d.className='mbm-cbar';
d.innerHTML='Your code '+code+' is on: <b>$97</b> <s>$247</s> for 72 hours. Ends Wednesday, Dec 16, 6:10 PM Eastern.<span></span>';
document.body.insertBefore(d,document.body.firstChild);var t=d.querySelector('span');
function p(n){return(n<10?'0':'')+n}(function tick(){var s=Math.max(0,Math.floor((END-Date.now())/1000));t.textContent=p(Math.floor(s/3600))+':'+p(Math.floor(s%3600/60))+':'+p(s%60);if(s<=0){d.remove();return}setTimeout(tick,1000)})()}
/* sales page: carry the code to the checkout */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="get-heard-and-paid-97"]');if(!a||/[?&]coupon=/.test(a.href))return;a.href=a.href+(a.href.indexOf('?')<0?'?':'&')+'coupon='+code},true);
/* checkout: type the code into the coupon box and press Apply */
var n=0;function apply(){var i=document.querySelector('[id^="coupon-"] input'),b=document.querySelector('[id^="coupon-"] button');if(!i||!b){if(n++<100)setTimeout(apply,150);return}
if(i.value.toUpperCase()===code)return;var s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;s.call(i,code);i.dispatchEvent(new Event('input',{bubbles:true}));setTimeout(function(){b.click()},250)}
function prices(){var t=document.querySelectorAll('.tk-price');for(var i=0;i<t.length;i++)t[i].innerHTML='$97 <s style="font-size:.42em;opacity:.55;vertical-align:middle">$247</s>';
var l=document.querySelectorAll('.tk-label');for(var j=0;j<l.length;j++)l[j].textContent='Get Heard and Paid · Your price for 72 hours';
var a=document.querySelectorAll('a[data-cta]');for(var k=0;k<a.length;k++){if(a[k].textContent.indexOf('$247')>-1)a[k].textContent=a[k].textContent.replace('$247','$97')}}
function go(){bar();prices();setTimeout(prices,1500);setTimeout(prices,4000);if(/get-heard-and-paid-97/.test(location.pathname))apply()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();</script>
<!-- MBM COUPON 72H END -->
