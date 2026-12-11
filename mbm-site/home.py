# musicbizmanifesto.com home page (Starter Kit opt-in), systeme page 45214402.
# Writes two Raw HTML blocks: home-a.html (header + hero, sits above the native form)
# and home-b.html (everything below the form). <!--MBM_VIDEO_BLOCK--> is swapped in the
# browser for the page's existing "Made in a closet" video block, kept word for word.
import os
from brand import CSS, FONTS, JS, COVERS, form_css, seal, stars, top_bar, footer

FORM_ID, BUTTON_ID = "optinform-d57ae0d4", "submit-button-14c5bf60"
OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

CARDS = [
    ("radio", "I make music, but nobody is hearing it.", "Radio Ready Scorecard",
     "Find the weak link before you spend another dollar promoting a song."),
    ("marketing", "I post, but nobody does anything.", "Music Marketing Quick Plan",
     "One clear message, sent to one clear person, in the place they already are."),
    ("ownership", "I don't know what I really control.", "Ownership Audit",
     "Know who owns your masters, splits and files before your next release."),
    ("pricing", "I keep lowering my price.", "Music Pricing + Dream Buyer Worksheet",
     "Name your sound, your value and your buyer. Then stand behind your price."),
    ("studio", "I think I need more gear first.", "$100 Home Studio Starter Checklist",
     "Finish songs with the gear you already have."),
    ("producer", "I'm guessing at the music under my tracks.", "Producer Fundamentals Cheat Sheet",
     "Twelve music basics in plain words, so you know what comes next."),
]
MARQUEE = ["OWN WHAT YOU MAKE", "FIND THE RIGHT KEY", "STOP POSTING. START MARKETING.", "YOU DON'T NEED MORE GEAR",
           "KNOW WHAT THE NOTES ARE DOING", "SELL YOUR MUSIC FOR WHAT IT'S WORTH", "PROTECT THE ASSET. BUILD THE BUSINESS. OWN THE FUTURE."]


def block_a():
    return f"""{FONTS}<style>{CSS}{form_css(FORM_ID, BUTTON_ID)}</style>
<div class="mbx">{top_bar("Get the kit")}
<section class="mb-hero">{stars()}
 <div class="mb-wrap mb-hero-grid">
  <div>
   <p class="mb-kick mb-rv"><span class="mb-rule"></span>No label. No permission. No rescue.</p>
   <h1 class="mb-h1 mb-rv" data-d="1">Stop waiting on the music industry <span class="mb-em mb-gold">to save you.</span></h1>
   <p class="mb-lead mb-rv" data-d="2">The Music Biz Manifesto Starter Kit finds the one problem holding your music back. Then it gives you a 30-day plan to fix that one first.</p>
   <ul class="mb-checks mb-rv" data-d="3"><li>Six areas, one score</li><li>Your lowest area, fixed first</li><li>Your next 30 days on one page</li></ul>
  </div>
  <div class="mb-art mb-rv" data-d="2"><div class="mb-seal">{seal("h")}</div>
   <img class="mb-cover" src="{COVERS['starter']}" alt="The Music Biz Manifesto Starter Kit by Terrance Wilburn" width="640" height="829" fetchpriority="high"></div>
 </div>
 <div class="mb-wrap mb-ask mb-rv" id="mbx-optin"><p class="mb-kick" style="justify-content:center"><span class="mb-rule"></span>The Starter Kit<span class="mb-rule" style="transform-origin:right;background:linear-gradient(90deg,var(--mb-gold),transparent)"></span></p>
  <h2 class="mb-h3">Where should I send your kit?</h2><p>Enter your first name and email, and I'll email you the kit.</p></div>
</section></div>"""


def block_b():
    cards = "".join(
        f'<div class="mb-card mb-rv" data-d="{i % 3 + 1}"><img src="{COVERS[k]}" alt="{t} cover" width="64" height="83" loading="lazy">'
        f'<div><q>“{q}”</q><p class="mb-tool">{t}</p><p>{r}</p></div></div>'
        for i, (k, q, t, r) in enumerate(CARDS))
    marquee = "".join(f"<span>{m}</span>" for m in MARQUEE * 2)
    return f"""<div class="mbx">
<section class="mb-proof"><div class="mb-wrap mb-proof-grid">
 <div class="mb-proof-item mb-rv"><div class="mb-num mb-gold">15</div><p>Published books since 2016</p></div>
 <div class="mb-proof-item mb-rv" data-d="1"><div class="mb-num mb-gold">6</div><p>Music business books in the Manifesto series</p></div>
 <div class="mb-proof-item mb-rv" data-d="2"><div class="mb-num mb-gold">2009</div><p>Crunk Rock sessions at King of Crunk Studios</p></div>
 <div class="mb-proof-item mb-rv" data-d="3"><div class="mb-num mb-gold">2023</div><p>Valedictorian, Full Sail University</p></div>
</div></section>
<div class="mb-marquee" aria-hidden="true"><div class="mb-track">{marquee}</div></div>

<section class="mb-light"><div class="mb-wrap mb-two">
 <div class="mb-rv"><p class="mb-kick"><span class="mb-rule"></span>Maybe this is you</p><h2 class="mb-h2">Busy every day. <span class="mb-em" style="color:var(--mb-gold-lo)">Still starting over.</span></h2></div>
 <div class="mb-rv" data-d="1"><p class="mb-big">Maybe you're working on everything at once: the music, the posts, the business, the gear. And nothing is moving.</p>
  <p class="mb-big">When everything is a priority, nothing gets fixed. You end up busy, broke and burnt out, starting over every few months.</p>
  <p class="mb-callout">You're not lazy, and you're not short on talent. You're fixing the wrong thing first. Find the one area that hurts most, fix it first, and let the rest wait their turn.</p></div>
</div></section>

<section class="mb-light" style="background:#F2F2F0;padding-top:90px"><div class="mb-wrap">
 <div class="mb-center mb-rv"><p class="mb-kick"><span class="mb-rule"></span>Inside the kit<span class="mb-rule" style="transform-origin:right;background:linear-gradient(90deg,var(--mb-gold),transparent)"></span></p>
  <h2 class="mb-h2">Which one <span class="mb-em" style="color:var(--mb-gold-lo)">sounds like you?</span></h2>
  <p class="mb-big" style="max-width:620px;margin:0 auto">Every tool in the kit fixes one real problem. Start with the one that hurts most.</p></div>
 <div class="mb-cards">{cards}</div>
 <div class="mb-center mb-rv" style="margin-top:46px"><a class="mb-btn mb-btn-gold" href="#mbx-optin">Send me all six <span class="mb-arrow">→</span></a></div>
</div></section>

<section class="mb-dark mb-glow"><div class="mb-wrap">
 <div class="mb-center mb-rv"><p class="mb-kick"><span class="mb-rule"></span>Your 30-day manifesto<span class="mb-rule" style="transform-origin:right;background:linear-gradient(90deg,var(--mb-gold),transparent)"></span></p>
  <h2 class="mb-h2" style="color:#fff">One focus a week. <span class="mb-em mb-gold">One result a week.</span></h2>
  <p class="mb-lead" style="margin:0 auto">No guessing what to do next.</p></div>
 <div class="mb-steps">
  <div class="mb-step mb-rv"><div class="mb-roman">I.</div><h3 class="mb-h3">Build</h3><p>Finish one complete song or project.</p></div>
  <div class="mb-step mb-rv" data-d="1"><div class="mb-roman">II.</div><h3 class="mb-h3">Own</h3><p>Organize your rights, files, backups and fan contacts.</p></div>
  <div class="mb-step mb-rv" data-d="2"><div class="mb-roman">III.</div><h3 class="mb-h3">Market</h3><p>Send one clear message to one clear audience.</p></div>
  <div class="mb-step mb-rv" data-d="3"><div class="mb-roman">IV.</div><h3 class="mb-h3">Monetize</h3><p>Make one honest offer and ask for the sale.</p></div>
 </div>
 <div class="mb-pair">
  <div class="mb-pane mb-rv"><p class="mb-kick">Picture this</p><p>The next 30 days with one clear focus each week, and one finished, owned, marketed song at the end.</p></div>
  <div class="mb-pane mb-loss mb-rv" data-d="1"><p class="mb-kick">Or this</p><p>A year from now with nothing changed: still doing everything, still starting over.</p></div>
 </div>
</div></section>

<section class="mb-dark" style="border-top:1px solid var(--mb-line);padding:96px 0"><div class="mb-narrow mb-center">
 <p class="mb-kick mb-rv"><span class="mb-rule"></span>What Serita told me<span class="mb-rule" style="transform-origin:right;background:linear-gradient(90deg,var(--mb-gold),transparent)"></span></p>
 <p class="mb-quote mb-rv" data-d="1">“I went from stuck and unsure to writing, creating, and confidently sharing my music in just weeks!”</p>
 <p class="mb-who mb-rv" data-d="2">Serita</p>
</div></section>

<section class="mb-light"><div class="mb-wrap mb-two" style="align-items:center">
 <div class="mb-rv" style="background:#0B0B0B;border-radius:4px;padding:40px">{seal("a")}</div>
 <div class="mb-rv" data-d="1"><p class="mb-kick"><span class="mb-rule"></span>Who's behind the manifesto</p><h2 class="mb-h2">I'm Terrance Wilburn.</h2>
  <p class="mb-big">I recorded my first demo with a VCR, a cardboard box and a Pringles can for a pop filter. I didn't wait for permission.</p>
  <p class="mb-big">In 2009 I worked the Crunk Rock sessions at King of Crunk Studios, and my name isn't in the credits. I learned this business the expensive way, so you don't have to.</p>
  <p class="mb-big">Since 2016 I've written 15 books, six of them on the music business. This kit pulls the most useful tool out of each one.</p></div>
</div></section>

<section class="mb-dark mb-glow"><div class="mb-wrap"><div class="mb-video mb-rv"><!--MBM_VIDEO_BLOCK--></div></div></section>

<section class="mb-dark" style="border-top:1px solid var(--mb-line)"><div class="mb-narrow">
 <div class="mb-rv"><p class="mb-kick"><span class="mb-rule"></span>Get the kit</p><h2 class="mb-h2" style="color:#fff">Stop waiting. <span class="mb-em mb-gold">Start with one fix.</span></h2>
  <p class="mb-lead">Here's what's inside the Music Biz Manifesto Starter Kit:</p></div>
 <ul class="mb-list mb-rv" data-d="1">
  <li>A score sheet for six areas: getting heard, marketing, ownership, pricing, home studio and music basics</li>
  <li>What your score means, and what to do tonight about your lowest area</li>
  <li>A map to six guides, one for each problem</li>
  <li>Your 30-day manifesto: one focus a week, one outcome a week</li>
 </ul>
 <p class="mb-guarantee mb-rv">If this kit doesn't show you one thing you're doing wrong before your next release, delete it.</p>
 <div class="mb-rv"><a class="mb-btn mb-btn-gold" href="#mbx-optin">Send me the Starter Kit <span class="mb-arrow">→</span></a></div>
 <p class="mb-ps mb-rv"><b>P.S.</b> Nobody is coming to build the career for you. Get the kit, find your lowest area tonight, and fix that one first.</p>
</div></section>
{footer()}
</div>{JS}"""


if __name__ == "__main__":
    a, b = block_a(), block_b()
    open(os.path.join(OUT, "home-a.html"), "w").write(a)
    open(os.path.join(OUT, "home-b.html"), "w").write(b)
    print("home-a", len(a), "home-b", len(b))
