"""Brand skin for pages built from systeme's own blocks (checkout forms, two-column order pages).

It goes in the page's header code, so no block on the page is moved or replaced and the checkout keeps working.
What it changes: fonts (Fraunces headlines, Montserrat text), the gold gradient button, gold-edged boxes,
and a fade-up as each box comes into view. If the script can't run, everything stays visible.

Some systeme pages name the pay button "payment-button-..." and others "paymentbutton-...": both are covered.
__HERO__ is replaced at apply time with the id of the page's big top line (a Text block on some pages).
Writes out/skin/native-skin.html
"""
import os

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,650;1,9..144,500&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

CSS = """
body,[id^="text-"],[id^="text-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),[id^="bulletlist-"],[id^="bulletlist-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),[id^="faqitem-"],[id^="faqitem-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),[id^="field-"],[id^="offerprice-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),[id^="menu-"] a,label{font-family:Montserrat,Arial,sans-serif!important}
[id^="headline-"],[id^="headline-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),#__HERO__,#__HERO__ *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path){font-family:Fraunces,Georgia,serif!important;font-weight:650!important;letter-spacing:-.005em}
#__HERO__ em,#__HERO__ i{font-style:italic;color:#D4AF37}
[id^="paymentbutton-"] button,button[id^="paymentbutton-"]{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;background-size:200% 100%!important;color:#231A03!important;border:0!important;border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.12em!important;text-transform:uppercase!important;box-shadow:0 14px 34px rgba(212,175,55,.22)!important;transition:background-position .6s,transform .25s,box-shadow .25s!important}
[id^="paymentbutton-"] button:hover,button[id^="paymentbutton-"]:hover{background-position:100% 0!important;transform:translateY(-2px);box-shadow:0 18px 40px rgba(212,175,55,.3)!important}
[id^="paymentbutton-"] button *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path),button[id^="paymentbutton-"] *:not(i):not([class^="fa"]):not([class*=" fa-"]):not(svg):not(path){color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important}
[id^="field-"] input,[id^="field-"] select,input[id^="field-"],select[id^="field-"]{border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-size:16px!important}
[id^="field-"] input:focus,[id^="field-"] select:focus,input[id^="field-"]:focus,select[id^="field-"]:focus{outline:none!important;border-color:#B8923D!important;box-shadow:0 0 0 3px rgba(212,175,55,.25)!important}
.mbs-box{border-radius:8px!important;transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
html.mbs-js .mbs-box{opacity:0;transform:translateY(22px)}
html.mbs-js .mbs-box.in{opacity:1;transform:none}
.mbs-box:hover{box-shadow:0 18px 44px rgba(0,0,0,.35)}
@media (prefers-reduced-motion:reduce){html.mbs-js .mbs-box{opacity:1;transform:none}}
"""

JS = """<script>(function(){var d=document.documentElement;d.classList.add('mbs-js');
function boxes(){var out=[],rows=document.querySelectorAll('[id^="row-"]');for(var i=0;i<rows.length;i++){var r=rows[i],s=getComputedStyle(r);
if(parseFloat(s.borderTopWidth)>0&&s.borderTopStyle!=='none'&&r.getBoundingClientRect().height>40)out.push(r)}return out}
function go(){var b=boxes();if(!b.length)return;for(var i=0;i<b.length;i++)b[i].classList.add('mbs-box');
if(!('IntersectionObserver' in window)){for(var j=0;j<b.length;j++)b[j].classList.add('in');return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var t=e.target;setTimeout(function(){t.classList.add('in')},60);io.unobserve(t)}})},{rootMargin:'0px 0px -6% 0px'});
for(var k=0;k<b.length;k++)io.observe(b[k])}
var n=0;(function wait(){if(document.querySelector('[id^="row-"]')||n>60){go();setTimeout(function(){var h=document.querySelectorAll('.mbs-box:not(.in)');for(var i=0;i<h.length;i++){var r=h[i].getBoundingClientRect();if(r.top<innerHeight)h[i].classList.add('in')}},2500)}else{n++;setTimeout(wait,100)}})();})();</script>"""


def skin():
    pb = "\n".join(l.replace('paymentbutton-', 'payment-button-') for l in CSS.splitlines() if 'paymentbutton-' in l)
    return f"<!-- MBM brand skin -->{FONTS}<style>{CSS}{pb}</style>{JS}<!-- /MBM brand skin -->"


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "skin")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "native-skin.html"), "w").write(skin())
    print(len(skin()))
