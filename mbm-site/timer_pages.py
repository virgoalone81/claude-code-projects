"""Countdown ("timer") pages for the two webinars.

Before a session starts, systeme shows its own countdown screen at the room address
(Days / Hours / Minutes / Seconds cards, no page content). That screen does load the
room page's footer code, so this file builds a footer snippet that:
  - adds a headline above the timer saying what it is for and what they'll see, and
  - restyles the timer in the brand.
It never touches systeme's own timer markup: it only puts a class on <html> while the
timer is on screen (CSS does the styling) and adds the headline as a sibling of #app.
When the timer hits zero and systeme draws the room, the class and headline go away.

His words (Dec 11, 7:06 PM ET): "the timer page needs this. If that's v81 send to that
timer page but the radio masterclass needs one on timer page. And change timer style".
"""
import os, re, json, html as H

MBM_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,600&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
V81_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')

SITES = {
    "mbm": dict(
        fonts=MBM_FONTS, head_font='Fraunces,Georgia,serif', head_weight=650, body_font='Montserrat,Arial,sans-serif',
        num_font='Fraunces,Georgia,serif', bg='radial-gradient(90% 55% at 50% 0%,#2A2110 0%,#0B0B0B 62%) #0B0B0B',
        cream='#F7F1E2', muted='#CFC5AB', gold='#D4AF37', dark='#231A03', card='#15120C',
        kick="Radio-Ready Masterclass · Terrance Wilburn",
        h1='When This Timer Hits Zero, <em>Your Class Starts.</em>',
        lead="Stay right here. Here is what you walk away with:",
        points=["Why the right people haven't heard you yet, and the move that fixes it",
                "How to make your home studio sound radio-ready before you buy more gear",
                "How to keep the rights to everything you make"],
        resp="Keep this tab open and turn your sound on.",
        kick_style="pill_text",
    ),
    "v81": dict(
        fonts=V81_FONTS, head_font='"Cormorant Garamond",Georgia,serif', head_weight=700, body_font='Inter,Arial,sans-serif',
        num_font='Inter,Arial,sans-serif', bg='#050506',
        cream='#F5F0E1', muted='#CFC6A8', gold='#D4AF37', dark='#1A1505', card='#111113',
        kick="How to get more leads · with Terrance Wilburn",
        h1='When This Timer Hits Zero, <em>Your Presentation Starts.</em>',
        lead="Stay right here. Every lead you miss calls the business down the street. Here is what you'll see:",
        points=["The 60-second rule: why the first business to answer wins the customer",
                "What AI can now do with the jobs that don't need you, without you learning a single app",
                "Why your customers ask ChatGPT who to call, and what decides whether it names you"],
        resp="Keep this tab open and turn your sound on.",
        kick_style="badge",
    ),
}


def snippet(key):
    s = SITES[key]
    on = "html.mbt-on"
    card = f"{on} #app>div>div>div>div"
    kick_css = (f"display:inline-block;background:{s['gold']};color:{s['dark']};font-weight:700;font-size:11px;letter-spacing:.12em;padding:6px 12px;border-radius:4px"
                if s["kick_style"] == "badge" else
                f"color:{s['gold']};font-weight:600;font-size:12px;letter-spacing:.3em")
    css = f"""
{on} body{{background:{s['bg']}!important;background-repeat:no-repeat!important;background-attachment:fixed!important;background-color:#0B0B0B!important}}
{on} #app>div{{min-height:0!important}}
{on} #app>div>div{{background:transparent!important;padding:22px 16px 70px!important;width:100%}}
{on} #app>div>div>div{{display:flex!important;flex-direction:row!important;flex-wrap:nowrap!important;justify-content:center!important;align-items:stretch!important;gap:16px;margin:0 auto!important;width:auto!important;max-width:100%}}
{card}{{background:{s['card']}!important;border:1px solid rgba(212,175,55,.45);border-radius:8px!important;box-shadow:0 18px 44px rgba(0,0,0,.5)!important;width:168px!important;min-width:0!important;box-sizing:border-box!important;height:auto!important;padding:0!important;margin:0!important;overflow:hidden}}
{card}>p:first-child{{background:transparent!important;color:{s['cream']}!important;font-family:{s['num_font']}!important;font-weight:700!important;font-size:76px!important;line-height:1!important;font-variant-numeric:lining-nums tabular-nums;padding:34px 0 26px!important;margin:0!important;text-align:center}}
{card}>p:last-child{{background:linear-gradient(110deg,#9A7623 0%,{s['gold']} 38%,#F3E2A6 60%,{s['gold']} 80%,#9A7623 100%)!important;color:{s['dark']}!important;font-family:{s['body_font']}!important;font-weight:700!important;font-size:12px!important;letter-spacing:.22em;text-transform:uppercase;padding:12px 0!important;margin:0!important;text-align:center}}
#mbt-head{{font-family:{s['body_font']};color:{s['cream']};max-width:780px;margin:0 auto;padding:56px 20px 0;text-align:center;box-sizing:border-box;opacity:0;transform:translateY(14px);transition:opacity .8s ease,transform .8s ease}}
#mbt-head.in{{opacity:1;transform:none}}
#mbt-head *{{box-sizing:border-box}}
#mbt-head .k{{{kick_css};text-transform:uppercase;margin:0 0 16px}}
#mbt-head h1{{font-family:{s['head_font']};font-weight:{s['head_weight']};font-size:46px;line-height:1.1;margin:0 0 14px;color:#FFFFFF}}
#mbt-head h1 em{{font-style:italic;color:{s['gold']}}}
#mbt-head .l{{font-size:16px;line-height:1.55;color:{s['muted']};margin:0 auto 14px;max-width:640px}}
#mbt-head ul{{list-style:none;padding:0;margin:0 auto 18px;max-width:600px;text-align:left}}
#mbt-head li{{position:relative;padding:0 0 10px 30px;font-size:16px;line-height:1.5}}
#mbt-head li:before{{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border-radius:50%;background:{s['gold']}}}
#mbt-head li:after{{content:"";position:absolute;left:6px;top:7px;width:5px;height:9px;border:solid {s['dark']};border-width:0 2px 2px 0;transform:rotate(45deg)}}
#mbt-head .r{{display:inline-block;font-weight:700;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:{s['gold']};border:1px solid rgba(212,175,55,.6);padding:11px 18px;border-radius:4px;margin:0}}
@media (max-width:640px){{
 #mbt-head{{padding:34px 16px 0}}#mbt-head h1{{font-size:32px}}#mbt-head li,#mbt-head .l{{font-size:15px}}#mbt-head .r{{font-size:12px}}
 {on} #app>div>div>div{{gap:8px}}
 {card}{{width:20vw!important}}
 {card}>p:first-child{{font-size:34px!important;padding:18px 0 14px!important}}
 {card}>p:last-child{{font-size:9px!important;letter-spacing:.08em;padding:9px 0!important}}
}}
@media (prefers-reduced-motion:reduce){{#mbt-head{{opacity:1;transform:none;transition:none}}}}
"""
    lis = "".join(f"<li>{H.escape(p)}</li>" for p in s["points"])
    head = (f'<p class="k">{H.escape(s["kick"])}</p><h1>{s["h1"]}</h1><p class="l">{H.escape(s["lead"])}</p>'
            f'<ul>{lis}</ul><p style="margin:0"><span class="r">{H.escape(s["resp"])}</span></p>')
    js = """<script>(function(){var R=document.documentElement,L={Days:1,Hours:1,Minutes:1,Seconds:1},HEAD=%s;
function timerOn(){var a=document.getElementById('app');if(!a)return false;var p=a.getElementsByTagName('p');if(p.length<8||p.length>12)return false;
var n=0;for(var i=0;i<p.length;i++){if(L[(p[i].textContent||'').trim()])n++}return n===4}
function tick(){var a=document.getElementById('app'),h=document.getElementById('mbt-head');
if(a&&timerOn()){R.classList.add('mbt-on');if(!h){h=document.createElement('div');h.id='mbt-head';h.innerHTML=HEAD;a.parentNode.insertBefore(h,a);setTimeout(function(){h.classList.add('in')},60)}}
else{R.classList.remove('mbt-on');if(h)h.parentNode.removeChild(h)}}
if(document.readyState==='complete')tick();else window.addEventListener('load',tick);setInterval(tick,400);})();</script>""" % json.dumps(head)
    return "<!-- MBT timer page: headline + timer style -->" + s["fonts"] + f"<style>{css}</style>" + js


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    for k in SITES:
        h = snippet(k)
        open(os.path.join(out, f"timer-{k}.html"), "w").write(h)
        txt = H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        words = " ".join(SITES[k]["points"]) + SITES[k]["lead"] + SITES[k]["kick"]
        bad = re.findall(r"\b(free|independent|indie|guarantee|virgo 81)\b", words, re.I)
        print(k, "words:", bad or "clean", "| length", len(h))
