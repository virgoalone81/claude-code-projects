"""Headline block for the VIRGO 81 webinar room (/ai-training-watch, page 47476453,
funnel "VIRGO 81 | Webinar: How to Get More Leads").

His ask (Dec 11, 6:11 PM ET): "Webinar room needs a headline to say what the timer is for
and benefit of watching". 7:00 PM: the first one went on the wrong page (MBM masterclass).
Sits above the webinar video. Before the presentation starts, systeme shows the buffer-time
countdown there; the headline says that countdown is the start time. Once the video plays,
the headline switches to "Your Presentation Is On." The three points are the
"What you'll see" points from his own registration page (/ai-training).
Matches the registration page look: Cormorant Garamond headline, Inter body, gold on black.
"""
import os, re, json, html as H

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')
KICK = "How to get more leads · with Terrance Wilburn"
WAIT_H = 'When The Timer Below Hits Zero, <em>Your Presentation Starts.</em>'
LIVE_H = 'Your Presentation Is On. <em>Watch It To The End.</em>'
LEAD = "Stay right here. Every lead you miss calls the business down the street. Here is what you'll see:"
POINTS = [
    "The 60-second rule: why the first business to answer wins the customer",
    "What AI can now do with the jobs that don't need you, without you learning a single app",
    "Why your customers ask ChatGPT who to call, and what decides whether it names you",
]
WAIT_R = "Keep this tab open and turn your sound on."
LIVE_R = "Turn your sound on and stay to the end."

CSS = """
.v8w{font-family:Inter,Arial,sans-serif;color:#F5F0E1;max-width:860px;margin:0 auto 26px;text-align:center;box-sizing:border-box}
.v8w *{box-sizing:border-box}
.v8w .k{display:inline-block;background:#D4AF37;color:#1A1505;font-weight:700;font-size:11px;letter-spacing:.12em;text-transform:uppercase;padding:6px 12px;border-radius:4px;margin:0 0 16px}
.v8w h1{font-family:"Cormorant Garamond",Georgia,serif;font-weight:700;font-size:46px;line-height:1.08;margin:0 0 14px;color:#FFFFFF}
.v8w h1 em{font-style:italic;color:#D4AF37}
.v8w .l{font-size:16px;line-height:1.55;color:#CFC6A8;margin:0 auto 14px;max-width:640px}
.v8w ul{list-style:none;padding:0;margin:0 auto 18px;max-width:600px;text-align:left}
.v8w li{position:relative;padding:0 0 10px 30px;font-size:16px;line-height:1.5;color:#F5F0E1}
.v8w li:before{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border-radius:50%;background:#D4AF37}
.v8w li:after{content:"";position:absolute;left:6px;top:7px;width:5px;height:9px;border:solid #1A1505;border-width:0 2px 2px 0;transform:rotate(45deg)}
.v8w .r{display:inline-block;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#D4AF37;border:1px solid rgba(212,175,55,.6);padding:11px 18px;border-radius:4px}
.v8w-js .v8w .rv{opacity:0;transform:translateY(14px);transition:opacity .7s ease,transform .7s ease}
.v8w-js .v8w .rv.in{opacity:1;transform:none}
@media (max-width:600px){.v8w h1{font-size:34px}.v8w li,.v8w .l{font-size:15px}.v8w .r{font-size:12px}}
@media (prefers-reduced-motion:reduce){.v8w-js .v8w .rv{opacity:1;transform:none;transition:none}}
"""

JS = """<script>(function(){var b=document.getElementById('v8w');if(!b)return;document.documentElement.classList.add('v8w-js');
var h=b.querySelector('h1'),r=b.querySelector('.r');var live=%s,liveR=%s;
function show(){var e=b.querySelectorAll('.rv:not(.in)');for(var i=0;i<e.length;i++)(function(x,i){setTimeout(function(){x.classList.add('in')},120*i)})(e[i],i)}
function go(){h.innerHTML=live;r.textContent=liveR}
document.addEventListener('play',function(e){if(e.target&&e.target.tagName==='VIDEO')go()},true);
function boot(){show();var v=document.querySelectorAll('video');for(var i=0;i<v.length;i++){if(!v[i].paused)go()}}
if(document.readyState==='complete')setTimeout(boot,300);else window.addEventListener('load',function(){setTimeout(boot,300)});
setTimeout(show,2500);})();</script>"""


def block():
    lis = "".join(f'<li class="rv">{H.escape(p)}</li>' for p in POINTS)
    return (FONTS + f"<style>{CSS}</style>"
            f'<div class="v8w" id="v8w"><p class="k rv">{H.escape(KICK)}</p>'
            f'<h1 class="rv">{WAIT_H}</h1><p class="l rv">{H.escape(LEAD)}</p><ul>{lis}</ul>'
            f'<p class="rv" style="margin:0"><span class="r">{H.escape(WAIT_R)}</span></p></div>'
            + JS % (json.dumps(LIVE_H), json.dumps(LIVE_R)))


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    h = block()
    open(os.path.join(out, "virgo-room-head.html"), "w").write(h)
    txt = H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
    bad = re.findall(r"\b(free|guarantee|virgo 81)\b", txt, re.I)
    print("words:", bad or "clean", "| length", len(h))
