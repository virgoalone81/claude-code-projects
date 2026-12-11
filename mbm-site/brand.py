# Music Biz Manifesto brand system for systeme.io Raw HTML blocks.
# Same build quality as virgo81.com (obsidian, brushed gold, editorial type, scroll transitions),
# with MBM's own type and marks: Montserrat headlines, Inter body, Cormorant Garamond italic accents.
import random

CDN = "https://d1yei2z3i6k35z.cloudfront.net/8133091/"
COVERS = {
    "starter": CDN + "6b1c03e4596983.01173182_MBM-cover-starter-kit.jpg",
    "diagnostic": CDN + "6b1c4971d04d81.82140422_MBM-cover-growth-diagnostic.jpg",
    "ownership": CDN + "6b1c03e457a141.57654621_MBM-cover-ownership-audit.jpg",
    "studio": CDN + "6b1c03e44fc811.62251204_MBM-cover-studio-checklist.jpg",
    "producer": CDN + "6b1c03e451ca08.05980981_MBM-cover-producer-cheat-sheet.jpg",
    "marketing": CDN + "6b1c03e45a0d58.36278114_MBM-cover-marketing-quick-plan.jpg",
    "radio": CDN + "6b1c03e46970f4.19857617_MBM-cover-radio-scorecard.jpg",
    "pricing": CDN + "6b1c03e46a6993.83779561_MBM-cover-pricing-worksheet.jpg",
    "release": CDN + "6b1c03e4615da7.84702441_MBM-cover-release-mistakes.jpg",
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500;1,600&family=Inter:wght@400;500;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">')

CSS = r"""
:root{--mb-bg:#08080A;--mb-bg2:#0E0E12;--mb-gold:#D4AF37;--mb-gold-hi:#F3E2A6;--mb-gold-lo:#9A7623;--mb-ivory:#F3EEE4;--mb-paper:#F9F9F9;--mb-ink:#121212;--mb-slate:#4A6984;--mb-mute:rgba(243,238,228,.68);--mb-line:rgba(212,175,55,.22);--mb-ease:cubic-bezier(.2,.7,.2,1)}
.mbx{font-family:Inter,"Helvetica Neue",Arial,sans-serif;color:var(--mb-ivory);background:var(--mb-bg);text-align:left;line-height:1.6;-webkit-font-smoothing:antialiased;overflow:hidden}
.mbx *{box-sizing:border-box}
.mbx a{color:inherit}
.mbx p{margin:0 0 1em}
.mb-wrap{max-width:1160px;margin:0 auto;padding:0 24px}
.mb-narrow{max-width:760px;margin:0 auto;padding:0 24px}
.mb-kick{font-family:Inter,sans-serif;font-weight:600;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--mb-gold);display:flex;align-items:center;gap:14px;margin:0 0 22px}
.mb-kick .mb-rule{display:inline-block;width:44px;height:1px;background:linear-gradient(90deg,transparent,var(--mb-gold));transform-origin:left}
.mb-h1{font-family:Montserrat,sans-serif;font-weight:800;font-size:clamp(40px,6.4vw,82px);line-height:1.02;letter-spacing:-.025em;color:#fff;margin:0 0 26px}
.mb-h2{font-family:Montserrat,sans-serif;font-weight:800;font-size:clamp(30px,4.2vw,54px);line-height:1.08;letter-spacing:-.02em;margin:0 0 18px;color:inherit}
.mb-h3{font-family:Montserrat,sans-serif;font-weight:700;font-size:20px;line-height:1.3;margin:0 0 8px}
.mb-em{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;letter-spacing:0;font-size:1.08em;white-space:nowrap}
.mb-gold{background:linear-gradient(100deg,var(--mb-gold-lo) 0%,var(--mb-gold) 30%,var(--mb-gold-hi) 50%,var(--mb-gold) 70%,var(--mb-gold-lo) 100%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:mb-shine 7s linear infinite}
.mb-lead{font-size:clamp(17px,1.6vw,20px);color:var(--mb-mute);max-width:560px;line-height:1.65}
.mb-btn{display:inline-flex;align-items:center;justify-content:center;gap:12px;font-family:Montserrat,sans-serif;font-weight:800;font-size:13px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;padding:18px 30px;border-radius:2px;position:relative;overflow:hidden;transition:transform .35s var(--mb-ease),box-shadow .35s var(--mb-ease)}
.mb-btn-gold{background:linear-gradient(120deg,#B8912A,var(--mb-gold) 45%,#E9CF7A);color:#0B0B0B!important;box-shadow:0 10px 34px rgba(212,175,55,.22)}
.mb-btn-gold:after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);transition:left .8s var(--mb-ease)}
.mb-btn-gold:hover{transform:translateY(-2px);box-shadow:0 16px 44px rgba(212,175,55,.32)}
.mb-btn-gold:hover:after{left:130%}
.mb-btn-line{border:1px solid rgba(212,175,55,.55);color:var(--mb-gold-hi)!important;background:transparent}
.mb-btn-line:hover{background:rgba(212,175,55,.08)}
.mb-arrow{display:inline-block;transition:transform .35s var(--mb-ease)}
.mb-btn:hover .mb-arrow{transform:translateX(5px)}
/* fixed header */
.mb-top{position:fixed;top:0;left:0;right:0;z-index:60;display:flex;align-items:center;justify-content:space-between;padding:14px 24px;background:rgba(8,8,10,.72);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(212,175,55,.14);transition:padding .4s var(--mb-ease)}
.mb-brand{display:flex;align-items:center;gap:12px;text-decoration:none;font-family:Montserrat,sans-serif;font-weight:700;font-size:13px;letter-spacing:.28em;color:#fff!important}
.mb-brand b{color:var(--mb-gold);font-weight:800}
.mb-brand svg{width:34px;height:34px;flex:0 0 34px}
.mb-top .mb-btn{padding:11px 18px;font-size:11px}
/* hero */
.mb-hero{position:relative;padding:150px 0 70px;background:radial-gradient(1000px 520px at 82% 18%,rgba(212,175,55,.13),transparent 62%),radial-gradient(800px 600px at 0% 100%,rgba(74,105,132,.16),transparent 60%),var(--mb-bg)}
.mb-stars{position:absolute;inset:0;pointer-events:none}
.mb-stars i{position:absolute;width:2px;height:2px;border-radius:50%;background:var(--mb-gold-hi);opacity:.15;animation:mb-twinkle 4s ease-in-out infinite}
.mb-hero-grid{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.mb-checks{list-style:none;padding:0;margin:26px 0 0;display:flex;flex-wrap:wrap;gap:12px 26px}
.mb-checks li{display:flex;align-items:center;gap:10px;font-weight:500;color:var(--mb-ivory);font-size:15px}
.mb-checks li:before{content:"";width:18px;height:18px;flex:0 0 18px;border:1px solid var(--mb-gold);border-radius:50%;background:radial-gradient(circle,var(--mb-gold) 0 3px,transparent 4px)}
.mb-art{position:relative;display:flex;justify-content:center;align-items:center;min-height:460px}
.mb-seal{position:absolute;width:min(470px,100%);aspect-ratio:1;opacity:.85}
.mb-seal .mb-spin{transform-origin:50% 50%;animation:mb-spin 60s linear infinite}
.mb-cover{position:relative;width:min(300px,70%);height:auto;border-radius:3px;box-shadow:0 40px 80px rgba(0,0,0,.65),0 0 0 1px rgba(212,175,55,.25);transform:perspective(1200px) rotateY(-9deg) rotateX(2deg);animation:mb-float 7s ease-in-out infinite}
.mb-ask{text-align:center;padding-top:54px}
.mb-ask .mb-h3{font-size:clamp(22px,2.4vw,28px);color:#fff;margin-bottom:6px}
.mb-ask p{color:var(--mb-mute);margin:0}
/* proof + marquee */
.mb-proof{border-top:1px solid var(--mb-line);border-bottom:1px solid var(--mb-line);background:var(--mb-bg2)}
.mb-proof-grid{display:grid;grid-template-columns:repeat(4,1fr)}
.mb-proof-item{padding:34px 24px;border-left:1px solid var(--mb-line)}
.mb-proof-item:first-child{border-left:0}
.mb-num{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;font-size:46px;line-height:1;margin-bottom:8px}
.mb-proof-item p{margin:0;font-size:13px;letter-spacing:.06em;color:var(--mb-mute);text-transform:uppercase;line-height:1.5}
.mb-marquee{overflow:hidden;border-bottom:1px solid var(--mb-line);padding:18px 0;background:var(--mb-bg)}
.mb-track{display:flex;width:max-content;animation:mb-marquee 48s linear infinite}
.mb-track span{font-family:Montserrat,sans-serif;font-weight:700;font-size:13px;letter-spacing:.3em;color:rgba(243,238,228,.55);white-space:nowrap;padding:0 26px}
.mb-track span:after{content:"\2726";color:var(--mb-gold);margin-left:52px;letter-spacing:0}
/* light sections */
.mb-light{background:var(--mb-paper);color:var(--mb-ink);padding:110px 0}
.mb-light .mb-kick{color:var(--mb-gold-lo)}
.mb-light p{color:#3a3a3a}
.mbx .mb-callout{border-left:2px solid var(--mb-slate);background:#EEF1F4;padding:22px 26px;margin:30px 0 0;font-size:18px;color:var(--mb-ink)!important;font-weight:500}
.mb-two{display:grid;grid-template-columns:.9fr 1.1fr;gap:70px;align-items:start}
.mb-big{font-size:19px;line-height:1.7}
/* cards */
.mb-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:48px}
.mb-card{background:#fff;border:1px solid #E6E6E6;border-radius:4px;padding:26px;display:flex;gap:18px;align-items:flex-start;transition:transform .45s var(--mb-ease),box-shadow .45s var(--mb-ease),border-color .45s}
.mb-card:hover{transform:translateY(-6px);box-shadow:0 22px 50px rgba(0,0,0,.09);border-color:rgba(212,175,55,.6)}
.mb-card img{width:64px;height:auto;flex:0 0 64px;border-radius:2px;box-shadow:0 8px 18px rgba(0,0,0,.18)}
.mb-card q{display:block;quotes:none;font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:600;font-size:21px;line-height:1.25;color:var(--mb-ink);margin-bottom:10px}
.mb-card .mb-tool{font-family:Montserrat,sans-serif;font-weight:800;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--mb-slate);margin:0 0 6px}
.mb-card p{font-size:15px;margin:0;color:#444}
.mb-center{text-align:center}
.mb-center .mb-kick{justify-content:center}
/* dark sections */
.mb-dark{background:var(--mb-bg);padding:110px 0;position:relative}
.mb-dark.mb-glow{background:radial-gradient(900px 500px at 50% 0%,rgba(212,175,55,.09),transparent 65%),var(--mb-bg)}
.mb-steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--mb-line);border-bottom:1px solid var(--mb-line);margin-top:50px}
.mb-step{padding:36px 26px;border-left:1px solid var(--mb-line)}
.mb-step:first-child{border-left:0}
.mb-roman{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-size:22px;color:var(--mb-gold);margin-bottom:26px}
.mb-step .mb-h3{color:#fff;font-size:22px}
.mb-step p{color:var(--mb-mute);margin:0;font-size:15px}
.mb-pair{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:46px}
.mb-pane{padding:30px;border:1px solid var(--mb-line);border-radius:3px;background:rgba(255,255,255,.02)}
.mb-pane .mb-kick{margin-bottom:12px}
.mb-pane p{margin:0;font-size:18px;color:var(--mb-ivory)}
.mb-pane.mb-loss .mb-kick{color:#9aa7b4}
.mb-pane.mb-loss p{color:rgba(243,238,228,.58)}
.mb-quote{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:500;font-size:clamp(28px,3.6vw,46px);line-height:1.25;color:#fff;margin:0 0 22px}
.mb-who{font-family:Montserrat,sans-serif;font-weight:700;font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:var(--mb-gold)}
.mb-about-seal{width:100%;max-width:360px;margin:0 auto;display:block}
.mb-list{list-style:none;padding:0;margin:26px 0 34px}
.mb-list li{position:relative;padding:14px 0 14px 34px;border-bottom:1px solid var(--mb-line);color:var(--mb-ivory)}
.mb-list li:before{content:"";position:absolute;left:0;top:19px;width:16px;height:16px;border:1px solid var(--mb-gold);transform:rotate(45deg)}
.mbx .mb-guarantee{font-size:15px;color:var(--mb-mute);border-left:2px solid var(--mb-slate);padding:6px 0 6px 18px;margin:0 0 30px}
.mbx .mb-ps{margin-top:40px;color:var(--mb-mute);font-size:16px}
.mb-ps b{color:var(--mb-gold)}
.mb-foot{border-top:1px solid var(--mb-line);padding:46px 0 60px;text-align:center;background:var(--mb-bg)}
.mb-foot p{font-size:12px;color:rgba(243,238,228,.45);margin:14px 0 0;letter-spacing:.04em}
.mb-foot a{color:rgba(243,238,228,.7)!important;text-decoration:none;margin:0 8px}
.mb-foot a:hover{color:var(--mb-gold)!important}
.mb-video{max-width:860px;margin:0 auto}
.mb-seal-svg{width:100%;height:auto;display:block}
/* existing video block, restyled to the brand */
.mbx .mb-video .mbm-vbox{margin:0 auto;padding:0;max-width:860px}
.mbx .mb-video .mbm-vbox .eyebrow{font-family:Inter,sans-serif;font-weight:600;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--mb-gold)}
.mbx .mb-video .mbm-vbox h3{font-family:Montserrat,sans-serif;font-weight:800;letter-spacing:-.02em;font-size:clamp(32px,4.4vw,52px);line-height:1.08;color:#fff;margin:10px 0 14px}
.mbx .mb-video .mbm-vbox .mbm-vlead{color:var(--mb-mute);font-size:17px}
.mbx .mb-video .mbm-vid{border:1px solid rgba(212,175,55,.45);border-radius:6px;background:#000;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.mbx .mb-video .mbm-vid video{background:#000}
.mbx .mb-video .mbm-vid .mbm-vplay{background:linear-gradient(120deg,#B8912A,#D4AF37 45%,#E9CF7A);color:#0B0B0B;font-family:Montserrat,sans-serif;font-weight:800;border-radius:3px;letter-spacing:.14em}
.mbx .mb-video .mbm-vid .mbm-vplay i{border-color:transparent transparent transparent #0B0B0B}
.mbx .mb-video .mbm-vbox .mbm-vnote{color:var(--mb-mute)}
.mbx .mb-video .mbm-vbox .mbm-vnote a{color:var(--mb-gold)}

/* transitions */
.mb-js .mb-rv{opacity:0;transform:translateY(28px);transition:opacity 1s var(--mb-ease),transform 1s var(--mb-ease)}
.mb-js .mb-rv[data-d="1"]{transition-delay:.12s}.mb-js .mb-rv[data-d="2"]{transition-delay:.24s}.mb-js .mb-rv[data-d="3"]{transition-delay:.36s}.mb-js .mb-rv[data-d="4"]{transition-delay:.48s}.mb-js .mb-rv[data-d="5"]{transition-delay:.6s}
.mb-js .mb-rv.mb-in{opacity:1;transform:none}
.mb-js .mb-rule{transform:scaleX(0);transition:transform 1.2s var(--mb-ease) .2s}
.mb-js .mb-in .mb-rule,.mb-js .mb-rule.mb-in{transform:scaleX(1)}
@keyframes mb-shine{to{background-position:-220% 0}}
@keyframes mb-twinkle{0%,100%{opacity:.08}50%{opacity:.7}}
@keyframes mb-spin{to{transform:rotate(360deg)}}
@keyframes mb-float{0%,100%{transform:perspective(1200px) rotateY(-9deg) rotateX(2deg) translateY(0)}50%{transform:perspective(1200px) rotateY(-9deg) rotateX(2deg) translateY(-12px)}}
@keyframes mb-marquee{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.mbx *{animation:none!important;transition:none!important}.mb-js .mb-rv{opacity:1;transform:none}.mb-js .mb-rule{transform:none}}
/* phones */
@media (max-width:900px){
 .mb-hero{padding:118px 0 40px}
 .mb-hero-grid,.mb-two{grid-template-columns:1fr;gap:34px}
 .mb-art{min-height:340px;order:2}
 .mb-cards{grid-template-columns:1fr}
 .mb-steps{grid-template-columns:1fr 1fr}
 .mb-step:nth-child(3){border-left:0}
 .mb-step{border-top:1px solid var(--mb-line)}
 .mb-proof-grid{grid-template-columns:1fr 1fr}
 .mb-proof-item:nth-child(3){border-left:0}
 .mb-proof-item{border-top:1px solid var(--mb-line)}
 .mb-pair{grid-template-columns:1fr}
 .mb-light,.mb-dark{padding:76px 0}
}
@media (max-width:520px){
 .mb-wrap,.mb-narrow{padding:0 20px}
 .mb-top{padding:10px 16px}
 .mb-kick{letter-spacing:.16em;font-size:11px}
 .mb-brand{font-size:11px;letter-spacing:.2em}
 .mb-brand svg{width:28px;height:28px;flex-basis:28px}
 .mb-top .mb-btn{padding:9px 12px;font-size:10px;letter-spacing:.12em}
 .mb-steps{grid-template-columns:1fr}
 .mb-step{border-left:0}
 .mb-num{font-size:38px}
 .mb-proof-item{padding:24px 18px}
 .mb-card{padding:20px}
 .mb-btn{width:100%;padding:17px 18px}
 .mb-top .mb-btn{width:auto}
}
"""


def form_css(form_id, button_id, label=None):
    """Restyle a native systeme opt-in form from the page's own CSS (the form entity itself stays untouched)."""
    f, b = "#" + form_id, "#" + button_id
    # Label swap goes last and one level more specific, so it wins over the button text rule below.
    swap = (f"{f} {b} div{{font-size:0!important;letter-spacing:0!important}}{f} {b} div:after{{content:\"{label}\";font-size:14px!important;letter-spacing:.16em!important}}\n" if label else "")
    return f"""
{f}{{box-sizing:border-box!important;max-width:560px;width:calc(100% - 40px);margin:0 auto!important;background:linear-gradient(180deg,#141418,#0E0E12)!important;border:1px solid rgba(212,175,55,.42)!important;border-radius:6px!important;padding:30px!important;box-shadow:0 30px 70px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.04)}}
{f} input{{box-sizing:border-box!important;width:100%!important;background:#08080A!important;color:#F3EEE4!important;border:1px solid rgba(243,238,228,.16)!important;border-radius:3px!important;font-family:Inter,sans-serif!important;font-size:16px!important;padding:17px 18px!important;transition:border-color .3s,box-shadow .3s}}
{f} input::placeholder{{color:rgba(243,238,228,.45)!important}}
{f} input:focus{{outline:none!important;border-color:#D4AF37!important;box-shadow:0 0 0 3px rgba(212,175,55,.18)!important}}
{b}{{background:linear-gradient(120deg,#B8912A,#D4AF37 45%,#E9CF7A)!important;color:#0B0B0B!important;border:0!important;border-radius:3px!important;padding:19px 10px!important;box-shadow:0 12px 34px rgba(212,175,55,.24);transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}}
{b} div,{b}{{font-family:Montserrat,sans-serif!important;font-weight:800!important;font-size:14px!important;letter-spacing:.16em!important;text-transform:uppercase!important;color:#0B0B0B!important}}
{b}:hover{{transform:translateY(-2px);box-shadow:0 18px 44px rgba(212,175,55,.34)}}
@media (max-width:520px){{{f}{{padding:20px!important;width:calc(100% - 32px)}}}}
""" + swap


def seal(uid, ring_text="MUSIC BIZ MANIFESTO • GROWTH ADVISORY • OWN WHAT YOU MAKE • ", size=470, spin=True, mono_size=86):
    """MBM seal: a gold ring with circular text around the MBM monogram (original mark, not the VIRGO 81 seal)."""
    g = f"mbg{uid}"
    spin_cls = ' class="mb-spin"' if spin else ""
    return f"""<svg viewBox="0 0 400 400" aria-hidden="true" class="mb-seal-svg"><defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9A7623"/><stop offset=".45" stop-color="#F3E2A6"/><stop offset="1" stop-color="#B8912A"/></linearGradient><path id="{g}p" d="M200,200 m-150,0 a150,150 0 1,1 300,0 a150,150 0 1,1 -300,0"/></defs>
<circle cx="200" cy="200" r="188" fill="none" stroke="url(#{g})" stroke-width="1" opacity=".55"/><circle cx="200" cy="200" r="122" fill="none" stroke="url(#{g})" stroke-width="1" opacity=".7"/><circle cx="200" cy="200" r="114" fill="none" stroke="url(#{g})" stroke-width=".6" opacity=".35"/>
<g{spin_cls}><text font-family="Montserrat,sans-serif" font-weight="700" font-size="15.5" letter-spacing="5.2" fill="url(#{g})"><textPath href="#{g}p" textLength="936" lengthAdjust="spacing">{ring_text}</textPath></text></g>
<text x="200" y="{200 + mono_size * 0.35:.0f}" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="{mono_size}" letter-spacing="-3" fill="url(#{g})">MBM</text>
<g fill="#D4AF37"><path d="M200 6l4 6-4 6-4-6z"/><path d="M200 382l4 6-4 6-4-6z"/><path d="M6 200l6-4 6 4-6 4z"/><path d="M382 200l6-4 6 4-6 4z"/></g></svg>"""


def stars(n=26, seed=81):
    r = random.Random(seed)
    return '<div class="mb-stars" aria-hidden="true">' + "".join(
        f'<i style="left:{r.uniform(2, 98):.1f}%;top:{r.uniform(3, 95):.1f}%;animation-delay:{r.uniform(0, 4):.2f}s;animation-duration:{r.uniform(3, 6.5):.1f}s"></i>'
        for _ in range(n)) + "</div>"


JS = r"""<script>(function(){var d=document.documentElement;d.classList.add('mb-js');
function show(){var els=document.querySelectorAll('.mb-rv:not(.mb-in),.mb-rule:not(.mb-in)');
if(!('IntersectionObserver' in window)){for(var i=0;i<els.length;i++)els[i].classList.add('mb-in');return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('mb-in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
for(var j=0;j<els.length;j++)io.observe(els[j])}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show);else show();
/* If the page's own code redraws a block, its new parts get watched too. */
window.addEventListener('load',show);setTimeout(show,2500);setTimeout(show,6000);
setTimeout(function(){var h=document.querySelectorAll('.mb-hero .mb-rv,.mb-hero .mb-rule');for(var k=0;k<h.length;k++)h[k].classList.add('mb-in')},1800);
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href^="#mbx-optin"]');if(!a)return;var t=document.getElementById('mbx-optin');if(!t)return;ev.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});
setTimeout(function(){var f=document.querySelector('form[id^="optinform"] input');if(f)f.focus({preventScroll:true})},700)});
})();</script>"""


def top_bar(cta="Get the kit"):
    return (f'<header class="mb-top"><a class="mb-brand" href="/" aria-label="Music Biz Manifesto home">{seal("t", spin=False, mono_size=96)}'
            f'<span>MUSIC BIZ <b>MANIFESTO</b></span></a><a class="mb-btn mb-btn-line" href="#mbx-optin">{cta}</a></header>')


def footer():
    return ('<footer class="mb-foot"><div class="mb-wrap"><a class="mb-brand" href="/" style="justify-content:center">'
            + seal("f", spin=False, mono_size=96) + '<span>MUSIC BIZ <b>MANIFESTO</b></span></a>'
            '<p>By signing up you agree to get emails from Music Biz Manifesto. You can unsubscribe at any time.</p>'
            '<p><a href="/terms">Terms</a>·<a href="/privacy">Privacy</a>·<a href="/about">About</a>·<a href="/faq">FAQ</a></p>'
            '<p>info@musicbizmanifesto.com</p></div></footer>')
