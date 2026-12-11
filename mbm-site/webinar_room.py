"""Headline block for the Radio-Ready Masterclass room (/masterclass-live, page 46111643).

His ask (Dec 11, 6:11 PM ET): "Webinar room needs a headline to say what the timer
is for and benefit of watching". The block sits above the webinar video. Before the
class starts, systeme shows a countdown there; the headline says that countdown is
the start time. Once the video plays, the headline switches to "Your class is on."
Benefits come from his own registration page bullets (no "no label" wording, no money).
"""
import os, re, html as H
from books import FONT_LINK

KICK = "Radio-Ready Masterclass · Terrance Wilburn"
WAIT_H = 'When The Timer Below Hits Zero, <span class="gi">Your Class Starts.</span>'
LIVE_H = 'Your Class Is On. <span class="gi">Watch It To The End.</span>'
LEAD = "Stay right here. Here is what you walk away with:"
POINTS = [
    "Why the right people haven't heard you yet, and the move that fixes it",
    "How to make your home studio sound radio-ready before you buy more gear",
    "How to keep the rights to everything you make",
]
WAIT_R = "Keep this tab open and turn your sound on."
LIVE_R = "Turn your sound on and stay to the end."

CSS = """
.mbw{font-family:Montserrat,Arial,sans-serif;background:radial-gradient(120% 90% at 50% 0%,#2A2110 0%,#0B0B0B 60%);color:#F7F1E2;
 border:1px solid rgba(212,175,55,.35);border-radius:8px;padding:34px 28px 30px;margin:0 auto 22px;max-width:832px;text-align:center;box-sizing:border-box}
.mbw *{box-sizing:border-box}
.mbw .k{font-weight:600;font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#D4AF37;margin:0 0 14px}
.mbw h1{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:38px;line-height:1.12;margin:0 0 16px;color:#F7F1E2}
.mbw .gi{font-style:italic;background:linear-gradient(110deg,#B8923D 0%,#F3E2A6 45%,#D4AF37 70%,#B8923D 100%);background-size:220% 100%;
 -webkit-background-clip:text;background-clip:text;color:transparent;animation:mbwShine 6s ease-in-out infinite}
.mbw .l{font-size:16px;color:#CFC5AB;margin:0 0 12px}
.mbw ul{list-style:none;padding:0;margin:0 auto 16px;max-width:560px;text-align:left}
.mbw li{position:relative;padding:0 0 9px 30px;font-size:16px;line-height:1.5;color:#F7F1E2}
.mbw li:before{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border-radius:50%;background:#D4AF37}
.mbw li:after{content:"";position:absolute;left:6px;top:7px;width:5px;height:9px;border:solid #231A03;border-width:0 2px 2px 0;transform:rotate(45deg)}
.mbw .r{display:inline-block;margin:6px 0 0;font-weight:700;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#231A03;
 background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%);background-size:220% 100%;
 padding:12px 20px;border-radius:999px;animation:mbwShine 5s ease-in-out infinite}
.mbw-js .mbw .rv{opacity:0;transform:translateY(14px);transition:opacity .7s ease,transform .7s ease}
.mbw-js .mbw .rv.in{opacity:1;transform:none}
@keyframes mbwShine{0%,100%{background-position:100% 0}50%{background-position:0 0}}
@media (max-width:600px){.mbw{padding:26px 18px 24px}.mbw h1{font-size:28px}.mbw li,.mbw .l{font-size:15px}.mbw .r{font-size:12px;letter-spacing:.1em}}
@media (prefers-reduced-motion:reduce){.mbw .rv{opacity:1;transform:none;transition:none}.mbw .gi,.mbw .r{animation:none}}
"""

JS = """<script>(function(){var b=document.getElementById('mbw');if(!b)return;document.documentElement.classList.add('mbw-js');
var h=b.querySelector('h1'),r=b.querySelector('.r');
var live=%s,liveR=%s;
function show(){var e=b.querySelectorAll('.rv:not(.in)');for(var i=0;i<e.length;i++)(function(x,i){setTimeout(function(){x.classList.add('in')},120*i)})(e[i],i)}
function go(){h.innerHTML=live;r.textContent=liveR}
document.addEventListener('play',function(e){if(e.target&&e.target.tagName==='VIDEO')go()},true);
function boot(){show();var v=document.querySelectorAll('video');for(var i=0;i<v.length;i++){if(!v[i].paused)go()}}
if(document.readyState==='complete')setTimeout(boot,300);else window.addEventListener('load',function(){setTimeout(boot,300)});
setTimeout(show,2500);})();</script>"""


def block():
    import json
    lis = "".join(f'<li class="rv">{H.escape(p)}</li>' for p in POINTS)
    return (FONT_LINK + f"<style>{CSS}</style>"
            f'<div class="mbw" id="mbw"><p class="k rv">{H.escape(KICK)}</p>'
            f'<h1 class="rv">{WAIT_H}</h1><p class="l rv">{H.escape(LEAD)}</p><ul>{lis}</ul>'
            f'<p class="rv" style="margin:0"><span class="r">{H.escape(WAIT_R)}</span></p></div>'
            + JS % (json.dumps(LIVE_H), json.dumps(LIVE_R)))


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    h = block()
    open(os.path.join(out, "webinar-room-head.html"), "w").write(h)
    txt = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)
    txt = H.unescape(re.sub(r"<[^>]+>", " ", txt))
    bad = re.findall(r"\b(free|independent|indie|workshop|training|subscribe|label)\b", txt, re.I)
    print("words:", bad or "clean", "| length", len(h))
