# Welcome sequence (campaign 1234075, 3 emails) rewritten for winners, Dec 13, 2026.
# His order (Dec 13, 10:18 AM): "everything should be pivoted to talking to winners."
# PASTOR: Pain, Agitate, Solution (his story), Testimonial (future pace), Offer, Response. Fourth-grade words.
# No prices, no "free", no "independent", no money promises. P.S. and P.P.S. are sales lines.
# Same timing (1 day 7:30 PM, 2 days 7:30 PM, 2 days 3:30 AM), same sender, same sign-off.
import json, html, os

DIAG = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1c4971e95897.33501065_MBM-Music-Biz-Manifesto-Growth-Diagnostic.pdf"
SITE = "https://www.musicbizmanifesto.com"
SURV = SITE + "/survive-music-business-book"
LIB = SITE + "/library"
SERIES = SITE + "/series"

P = "<p style='margin-top: 1rem; margin-bottom: 1rem'><span style='font-size: 15px'>%s</span></p>"
LI = "<li><p style='margin-top: 0; margin-bottom: 0'><span style='font-size: 15px'>%s</span></p></li>"


def esc(t):
    return html.escape(t, quote=False)


def link(text, url):
    return "<a href='%s'><strong>%s</strong></a>" % (url, esc(text))


def build(parts):
    out = []
    for x in parts:
        if isinstance(x, list):
            out.append("<ul>" + "".join(LI % esc(i) for i in x) + "</ul>")
        elif isinstance(x, tuple):  # (before, link text, url, after)
            b, t, u, a = (list(x) + ["", ""])[:4] if len(x) < 4 else x
            out.append(P % (esc(b) + link(t, u) + esc(a)))
        else:
            out.append(P % esc(x))
    return "".join(out)


SIGN = "Terrance Wilburn ♃"

E = {}
E[6295044] = dict(
    subject="You're already winning. Here's the catch.",
    preview="Growth hides the one thing slowing you down.",
    parts=[
        "Hey {first_name},",
        "Welcome. I'm glad you're here.",
        "If you're reading this, you're already moving. The music is out. People are paying attention. The work is getting done.",
        "Here's the catch. Growth hides your weak spot.",
        "You post more when the real problem is the offer. You buy gear when the real problem is reach. You chase streams when the real problem is who owns the work.",
        "More effort on the wrong problem just costs you more time.",
        "I've written 15 books, six of them on the music business, and I coach 8-figure business owners. The ones who keep winning fix one problem at a time, starting with the right one.",
        "Picture 90 days from now. You know your weakest area. You fixed it first. Everything else gets easier because the leak is closed.",
        "That's what the Growth Diagnostic shows you. Six areas. One score each. Your lowest score is where you start.",
        ("", "Open your Growth Diagnostic", DIAG, ""),
        "Score all six areas tonight and find your lowest one.",
        SIGN,
        ("P.S. Most people who stall didn't run out of talent. They fixed the wrong thing first. Find yours tonight: ", "Open your Growth Diagnostic", DIAG, ""),
        ("P.P.S. Already know your weak spot? Each of my six books fixes one. ", "See all six side by side", SERIES, ""),
    ])

E[6295045] = dict(
    subject="My name isn't in the credits",
    preview="Here's what that taught me about owning what you build.",
    parts=[
        "Hey {first_name},",
        "In 2009 I worked at King of Crunk Studios on Lil Jon's Crunk Rock sessions. I was the first engineer assistant, an intern and the software consultant in the room.",
        "Look up the credits on that album. My name isn't there.",
        "It isn't the only time. My name is missing from a lot of work I did.",
        "Back then I thought being in the room was enough. I thought the work would speak for itself.",
        "It didn't. Making the work and owning the work are two different jobs.",
        "Here's where that hits a business that's already winning. The bigger you grow, the more you build: songs, beats, books, brands. If the ownership isn't locked down, a win can end up with somebody else's name on it.",
        "Picture your next big release with every master, every split and every credit already settled. No surprises. No calls you dread. Just your work, with your name on it.",
        "That's what Surviving the Music Business walks you through: own your masters, your rights and your career.",
        ("", "Get Surviving the Music Business", SURV, ""),
        "In my next email, I'll show you the four places growing owners get stuck, and the one sentence I'd write first.",
        SIGN,
        ("P.S. I went back to school in my 40s and graduated valedictorian from Full Sail University in 2023. You don't have to go that far. You get the short version in one book: ", "Get Surviving the Music Business", SURV, ""),
        ("P.P.S. Want all six books in one download? ", "Get the Complete Library", LIB, ""),
    ])

E[6295046] = dict(
    subject="Which one of these is you?",
    preview="Then do this one thing tonight.",
    parts=[
        "Hey {first_name},",
        "Owners who are growing tend to get stuck in one of four places:",
        ["We're busy, but it isn't adding up.", "Our posts get likes, but not buyers.", "We don't know what to fix first.", "Everything still runs through me."],
        "If one of those is you, I hear you. And I'm not going to tell you to post more.",
        "If I were in your seat tonight, here's the first thing I'd do. It takes about 10 minutes.",
        "Write one sentence that names the one buyer your business is for: who they are, what their day looks like, where they scroll and what they need when they find you.",
        "That one sentence decides what you post, where you post it and what you offer. Skip it, and you spend years talking to everybody and reaching nobody.",
        "Picture a year from now with that sentence on the wall. Every post has a job. Every offer fits. You stop guessing.",
        "Or picture a year from now with nothing changed: the same hours, the same posts, the same guessing.",
        "The six Music Biz Manifesto books each fix one of these areas: reach, marketing, ownership, pricing, production and craft. All six come in one download.",
        ("", "Get the Complete Library", LIB, ""),
        SIGN,
        ("P.S. Write that one sentence tonight. Then let The Mega Manual on Music Marketing, inside the library, turn it into one clear message and one clear offer: ", "Get the Complete Library", LIB, ""),
        ("P.P.S. Not sure which area is yours? Score all six first: ", "Open your Growth Diagnostic", DIAG, ""),
    ])


if __name__ == "__main__":
    import re
    out = {}
    for sid, e in E.items():
        h = build(e["parts"])
        out[str(sid)] = dict(subject=e["subject"], preview=e["preview"], html=h)
        t = html.unescape(re.sub(r"<[^>]+>", " ", h))
        hits = re.findall(r"\b(free|independent|indie|workshop|training|income|earn\w*|money|paid|\$\d)", t + e["subject"], re.I)
        print(sid, len(t.split()), "words", hits or "clean")
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "welcome_emails.json"), "w"), indent=1)
