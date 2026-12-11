# musicbizmanifesto.com home page, systeme page 45214402.
# Dec 11, 2026: Music Biz Manifesto is a music business growth advisory and strategy firm, for winners.
# One action: get the Growth Diagnostic (the opt-in form). Nothing from the old page stays.
# Writes two Raw HTML blocks: home-a.html (header + hero, above the native form)
# and home-b.html (everything below the form).
import os
from brand import CSS, FONTS, JS, COVERS, form_css, seal, stars, top_bar, footer

FORM_ID, BUTTON_ID = "optinform-d57ae0d4", "submit-button-14c5bf60"
BUTTON_LABEL = "Send me the Growth Diagnostic"
OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

AREAS = [
    ("Reach", "Are the right buyers hearing you, or just more people?"),
    ("Marketing", "Does every post point to one offer that sells?"),
    ("Ownership", "Is every master, split and file in your name, on paper?"),
    ("Pricing", "Is your price set for the buyer you have now?"),
    ("Production", "Can you deliver at a high level, on time, every time?"),
    ("Craft", "Do you and your team know why the hits work?"),
]
WAYS = [
    ("I.", "The Executive Briefing", "Music business intelligence for owners who move first. What's working now, in plain words."),
    ("II.", "Operating systems", "Plug-and-play templates and SOPs your team can run today, so nobody starts from scratch."),
    ("III.", "Implementation systems", "High-ticket self-paced courses with the SOPs built in, with seats for your whole team."),
    ("IV.", "Group coaching", "A small group of serious businesses. We find the bottleneck and fix it live."),
]
MARQUEE = ["OWN WHAT YOU MAKE", "PROTECT THE ASSET", "BUILD THE BUSINESS", "OWN THE FUTURE",
           "SELL FOR WHAT IT'S WORTH", "MARKETING THAT MOVES BUYERS", "GROWTH THAT LASTS"]
RULE_R = '<span class="mb-rule" style="transform-origin:right;background:linear-gradient(90deg,var(--mb-gold),transparent)"></span>'


def block_a():
    return f"""{FONTS}<style>{CSS}{form_css(FORM_ID, BUTTON_ID, BUTTON_LABEL)}</style>
<div class="mbx">{top_bar("Get the diagnostic")}
<section class="mb-hero">{stars()}
 <div class="mb-wrap mb-hero-grid">
  <div>
   <p class="mb-kick mb-rv"><span class="mb-rule"></span>Music business growth advisory</p>
   <h1 class="mb-h1 mb-rv" data-d="1">Growth strategy for the ones <span class="mb-em mb-gold">already winning.</span></h1>
   <p class="mb-lead mb-rv" data-d="2">Music Biz Manifesto is a growth advisory and strategy firm for artists, producers and music companies that are already moving. We help you sell more, protect what you own and keep the lead.</p>
   <ul class="mb-checks mb-rv" data-d="3"><li>Marketing that moves buyers</li><li>Rights and paperwork locked down</li><li>Growth that lasts</li></ul>
  </div>
  <div class="mb-art mb-rv" data-d="2"><div class="mb-seal">{seal("h")}</div>
   <img class="mb-cover" src="{COVERS['diagnostic']}" alt="The Music Biz Manifesto Growth Diagnostic by Terrance Wilburn" width="640" height="829" fetchpriority="high"></div>
 </div>
 <div class="mb-wrap mb-ask mb-rv" id="mbx-optin"><p class="mb-kick" style="justify-content:center"><span class="mb-rule"></span>The Growth Diagnostic{RULE_R}</p>
  <h2 class="mb-h3">Find the one limit on your growth.</h2><p>Enter your first name and email, and I'll send you the Growth Diagnostic.</p></div>
</section></div>"""


def block_b():
    areas = "".join(
        f'<div class="mb-card mb-rv" data-d="{i % 3 + 1}"><div class="mb-roman" style="margin:0;min-width:40px;color:var(--mb-gold-lo)">0{i + 1}</div>'
        f'<div><p class="mb-tool">{a}</p><q>{q}</q></div></div>'
        for i, (a, q) in enumerate(AREAS))
    ways = "".join(
        f'<div class="mb-step mb-rv" data-d="{i}"><div class="mb-roman">{n}</div><h3 class="mb-h3">{t}</h3><p>{d}</p></div>'
        for i, (n, t, d) in enumerate(WAYS))
    marquee = "".join(f"<span>{m}</span>" for m in MARQUEE * 2)
    return f"""<div class="mbx">
<section class="mb-proof"><div class="mb-wrap mb-proof-grid">
 <div class="mb-proof-item mb-rv"><div class="mb-num mb-gold">15</div><p>Published books</p></div>
 <div class="mb-proof-item mb-rv" data-d="1"><div class="mb-num mb-gold">6</div><p>Music business books in the Manifesto series</p></div>
 <div class="mb-proof-item mb-rv" data-d="2"><div class="mb-num mb-gold">8-figure</div><p>Business owners coached</p></div>
 <div class="mb-proof-item mb-rv" data-d="3"><div class="mb-num mb-gold">2023</div><p>Valedictorian, Full Sail University</p></div>
</div></section>
<div class="mb-marquee" aria-hidden="true"><div class="mb-track">{marquee}</div></div>

<section class="mb-light"><div class="mb-wrap mb-two">
 <div class="mb-rv"><p class="mb-kick"><span class="mb-rule"></span>The cost of winning</p><h2 class="mb-h2">More growth. <span class="mb-em" style="color:var(--mb-gold-lo)">Bigger leaks.</span></h2></div>
 <div class="mb-rv" data-d="1"><p class="mb-big">When you're winning, every problem costs more. A split nobody signed. A launch that sold less than it should have. A price set for the buyer you had last year. A team running on memory instead of a system.</p>
  <p class="mb-big">Each one looks small. Together they cap how far you go, and they get harder to fix the bigger you get.</p>
  <p class="mb-callout">You didn't get here by luck. You got here by moving fast. The next level comes from finding the one limit on your growth and fixing it first.</p></div>
</div></section>

<section class="mb-light" style="background:#F2F2F0;padding-top:90px"><div class="mb-wrap">
 <div class="mb-center mb-rv"><p class="mb-kick"><span class="mb-rule"></span>The Growth Diagnostic{RULE_R}</p>
  <h2 class="mb-h2">Six areas. One score. <span class="mb-em" style="color:var(--mb-gold-lo)">One limit to fix first.</span></h2>
  <p class="mb-big" style="max-width:640px;margin:0 auto">The diagnostic scores your business in the six areas that decide how far it grows. Your lowest score is your limit.</p></div>
 <div class="mb-cards">{areas}</div>
 <div class="mb-center mb-rv" style="margin-top:46px"><a class="mb-btn mb-btn-gold" href="#mbx-optin">Get the Growth Diagnostic <span class="mb-arrow">→</span></a></div>
</div></section>

<section class="mb-dark mb-glow"><div class="mb-wrap">
 <div class="mb-center mb-rv"><p class="mb-kick"><span class="mb-rule"></span>How we work{RULE_R}</p>
  <h2 class="mb-h2" style="color:#fff">Strategy you can run. <span class="mb-em mb-gold">Systems your team can use.</span></h2>
  <p class="mb-lead" style="margin:0 auto">Once you know your limit, you fix it with the right tool.</p></div>
 <div class="mb-steps">{ways}</div>
</div></section>

<section class="mb-light"><div class="mb-wrap mb-two" style="align-items:center">
 <div class="mb-rv" style="background:#0B0B0B;border-radius:4px;padding:40px">{seal("a")}</div>
 <div class="mb-rv" data-d="1"><p class="mb-kick"><span class="mb-rule"></span>Who leads the firm</p><h2 class="mb-h2">Terrance Wilburn</h2>
  <p class="mb-big">I help winners win. I've written 15 books, six of them on the music business, and I coach 8-figure business owners.</p>
  <p class="mb-big">I worked the Crunk Rock sessions at King of Crunk Studios in 2009, and I was the valedictorian of my class at Full Sail University in 2023.</p>
  <p class="mb-big">Music Biz Manifesto brings that work to the music businesses ready for their next level.</p></div>
</div></section>

<section class="mb-dark" style="border-top:1px solid var(--mb-line)"><div class="mb-narrow">
 <div class="mb-rv"><p class="mb-kick"><span class="mb-rule"></span>Start here</p><h2 class="mb-h2" style="color:#fff">Know your limit. <span class="mb-em mb-gold">Then move.</span></h2>
  <p class="mb-lead">Here's what's inside the Music Biz Manifesto Growth Diagnostic:</p></div>
 <ul class="mb-list mb-rv" data-d="1">
  <li>A score sheet for six areas: reach, marketing, ownership, pricing, production and craft</li>
  <li>What your score means, and the first move for your lowest area</li>
  <li>A map to the right guide for each area</li>
  <li>A 30-day plan: one focus a week, one outcome a week</li>
 </ul>
 <p class="mb-guarantee mb-rv">If it doesn't show you one limit worth fixing, delete it.</p>
 <div class="mb-rv"><a class="mb-btn mb-btn-gold" href="#mbx-optin">Send me the Growth Diagnostic <span class="mb-arrow">→</span></a></div>
 <p class="mb-ps mb-rv"><b>P.S.</b> The businesses that keep winning fix one limit at a time. Get the diagnostic and find yours today.</p>
</div></section>
{footer()}
</div>{JS}{label_js()}"""


def label_js():
    # The opt-in form is a shared master block, so its stored button text stays as is.
    # This sets the words people and search engines read, 3 seconds after the page has fully loaded,
    # so it never runs before the page's own code has drawn the form.
    # It changes the text node's value only (never swaps nodes), so the form's own updates keep working.
    return ("<script>(function(){var I='%s',L='%s';function f(){var b=document.getElementById(I);if(!b)return;"
            "b.setAttribute('aria-label',L);var d=b.querySelector('div'),t=d&&d.firstChild;"
            "if(t&&t.nodeType===3&&t.nodeValue!==L)t.nodeValue=L;}"
            "function g(){[3000,6000].forEach(function(ms){setTimeout(f,ms)})}"
            "if(document.readyState==='complete')g();else window.addEventListener('load',g);})();</script>"
            % (BUTTON_ID, BUTTON_LABEL))


if __name__ == "__main__":
    a, b = block_a(), block_b()
    open(os.path.join(OUT, "home-a.html"), "w").write(a)
    open(os.path.join(OUT, "home-b.html"), "w").write(b)
    print("home-a", len(a), "home-b", len(b))
