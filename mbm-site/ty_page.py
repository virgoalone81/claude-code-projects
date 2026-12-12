"""Growth Diagnostic thank-you page (/ty, page 45236595) in the new brand.

Keeps the page's existing words (written Dec 11) and links: the Diagnostic PDF, the inbox
steps, the 3 steps, the six paperbacks at $29.95 + $9.99 S&H, the Complete Library, YouTube.
Two lines changed: "turn the skill into income" -> "finish more work" (no money talk), and
"High-Ticket Music Biz Secrets" -> the book's full title.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS

PDF = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1c4971e95897.33501065_MBM-Music-Biz-Manifesto-Growth-Diagnostic.pdf"
PICKS = [
    ("radio", "My music is good, but nobody is hearing it.", "Find the right listener, build the right relationships, and write the hook that reaches them."),
    ("mega", "I post all the time, and nothing turns into sales.", "Build a clear message and a real offer before you ask for another stream."),
    ("surviving", "I'm not sure what I actually own.", "Own the work, learn the business, and build a career you control."),
    ("ht", "I keep lowering my price before anybody even asks.", "Set a real price, find the buyers who pay it, and finish the work."),
    ("six", "I think I need better gear before I can start.", "Build a working home studio on a budget and finish more work."),
    ("ps", "I make beats, but I can't explain why the chords work.", "Notes, chords, keys and scales in plain language."),
]

TCSS = """
.mbb .inbox{max-width:720px;margin:30px auto 0;text-align:left;background:rgba(212,175,55,.06);border:1px solid rgba(212,175,55,.3);border-radius:8px;padding:24px 28px}
.mbb .inbox h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:22px;color:var(--cream);margin:0 0 8px}
.mbb .inbox p,.mbb .inbox li{color:#CFC5AB;font-size:15.5px}
.mbb .inbox ol{margin:10px 0 6px 20px;padding:0}.mbb .inbox li{margin:0 0 8px}
.mbb .inbox b{color:var(--cream)}
.mbb .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;max-width:940px;margin:30px auto 0;text-align:left}
.mbb .steps div{background:#fff;border:1px solid #EDE4D1;border-radius:6px;padding:24px 24px 20px;box-shadow:0 10px 30px rgba(60,40,10,.05)}
.mbb .steps b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;color:#B8923D;line-height:1;margin-bottom:10px}
.mbb .steps h4{font-weight:700;font-size:16px;color:var(--ink);margin:0 0 6px}
.mbb .steps p{font-size:15px!important;margin:0;color:var(--ink2)}
.mbb .picks{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;max-width:1040px;margin:34px auto 0;text-align:left}
.mbb .pick{background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:24px;box-shadow:0 10px 30px rgba(60,40,10,.06);display:flex;flex-direction:column;transition:transform .3s,box-shadow .3s}
.mbb .pick:hover{transform:translateY(-4px);box-shadow:0 20px 44px rgba(60,40,10,.12)}
.mbb .pick img{max-width:120px;margin:0 auto 16px;filter:drop-shadow(0 14px 20px rgba(60,40,10,.25))}
.mbb .pick small{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:600}
.mbb .pick q{display:block;font-family:Fraunces,Georgia,serif;font-style:italic;font-size:18px;color:#9A7623;margin:6px 0 10px;quotes:none}
.mbb .pick h4{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:20px;color:var(--ink);margin:0 0 6px}
.mbb .pick p{font-size:14.5px!important;color:var(--ink2);flex:1}
.mbb .pick .btn{display:block;padding:14px 16px;font-size:12.5px}
.mbb .pick .btn small{color:#3B2E0A;letter-spacing:.04em;text-transform:none;font-size:11px;font-weight:600}
@media (max-width:900px){.mbb .steps,.mbb .picks{grid-template-columns:1fr}}
"""


def page():
    picks = ""
    for k, quote, line in PICKS:
        b = BOOKS[k]
        picks += (f'<div class="pick rv"><img src="{b["cover"]}" alt="{E(b["title"])} by Terrance Wilburn"><small>If this is you</small>'
                  f'<q>“{E(quote)}”</q><h4>{E(b["title"])}</h4><p>{E(line)}</p>'
                  f'<a class="btn" href="{SITE}{b["pb_path"]}">Get it · $29.95<small>Real paperback, mailed to you</small></a></div>')
    return f"""{FONT_LINK}<style>{CSS}{TCSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· You're in</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Your Growth Diagnostic is ready</p>
<h1 class="rv">You're In. <span class="gi">Now Use It.</span></h1>
<p class="sub rv" data-d="1">Download your Music Biz Manifesto Growth Diagnostic right now. A copy is also on its way to your email.</p>
<p class="rv" data-d="2" style="margin-top:26px"><a class="btn" href="{PDF}" target="_blank" rel="noopener">Download my Growth Diagnostic<small>PDF · opens in a new tab</small></a></p>
<div class="inbox rv"><h3>Do this now, or you could miss my emails</h3>
<p>A copy of your diagnostic and my next emails come by email. Inboxes hide new senders, so take 30 seconds:</p>
<ol><li>Find my email from <b>Terrance Wilburn</b> (info@musicbizmanifesto.com). Check Promotions or Spam.</li>
<li>Add <b>info@musicbizmanifesto.com</b> to your contacts.</li>
<li>Reply with one word: where it landed, Primary, Promotions or Spam. Your reply tells your inbox my emails belong with you.</li></ol>
<p style="font-size:13.5px;margin:0">iPhone Mail: open my email, tap my name, then Add to VIPs. Outlook or Hotmail: right-click my email, then Move to Focused or Not junk.</p></div>
</div></section>
<section class="light" style="padding-top:64px"><div class="w center">
<p class="kick rv">Three steps</p><h2 class="rv">The Diagnostic Shows The Limit. <span class="gi">The Book Fixes It.</span></h2>
<div class="steps"><div class="rv"><b>01</b><h4>Get the diagnostic</h4><p>Done. It's yours.</p></div>
<div class="rv"><b>02</b><h4>Find your limit</h4><p>Open the diagnostic. Score all six areas. Your lowest score is your limit.</p></div>
<div class="rv"><b>03</b><h4>Go deeper</h4><p>Get the book that fixes that one problem. Pick it below.</p></div></div>
</div></section>
<section class="light2"><div class="w center">
<p class="kick rv">Step 3</p><h2 class="rv">Pick The One That Sounds Like You</h2>
<p class="rv" style="max-width:640px;margin:0 auto">Every book is a real paperback, $29.95 plus $9.99 U.S. shipping and handling.</p>
<div class="picks">{picks}</div></div></section>
<section class="darks final"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Want the whole system?</p>
<h2 class="rv">Get All Six Books.</h2>
<p class="rv">Every area in your Growth Diagnostic, covered in one place. The complete Music Biz Manifesto digital library.</p>
<a class="btn rv" href="{SITE}/library">See the Complete Library<small>All six books, one download</small></a>
<p class="rv" style="margin-top:30px">Keep learning: <a href="https://www.youtube.com/@musicbizmanifesto" style="color:#D4AF37;text-decoration:underline" target="_blank" rel="noopener">watch me break it down on YouTube</a>. What's working in the music business now, in plain words.</p>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "ty.html")
    h = page()
    open(out, "w").write(h)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
    print("words:", re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|income)\b", txt, re.I) or "clean", len(h))
