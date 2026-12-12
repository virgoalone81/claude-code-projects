# The 6 e-book "empty cart" sequences (3 emails each), rewritten in PASTOR.
# Same order, same delays (1 h, 24 h, 48 h), same checkout links. No prices. No "free", no "independent".
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_emails import body
from book_emails import BOOKS

SITE = "https://www.musicbizmanifesto.com"
CARTS = {
    "radio": ([6188088, 6188093, 6188094], "/radio-order"),
    "mega": ([6188095, 6188096, 6188097], "/music-marketing-checkout"),
    "surviving": ([6188098, 6188099, 6188100], "/surviving-checkout"),
    "ht": ([6188101, 6188102, 6188103], "/high-ticket-checkout"),
    "six": ([6188104, 6188105, 6188106], "/six-figure-checkout"),
    "ps": ([6188107, 6188108, 6188109], "/12producersecrets-checkout"),
}
SHORT = {"radio": "The Radio Ready Report", "mega": "The Mega Manual", "surviving": "Surviving the Music Business",
         "ht": "High-Ticket Music Business Secrets", "six": "The Six-Figure Home Recording Blueprint", "ps": "12 Producer Secrets"}


def cap(t):
    return t[:1].upper() + t[1:]


def emails(k):
    b = BOOKS[k]
    ids, path = CARTS[k]
    book, short = b["book"], SHORT[k]
    url = SITE + path
    back = ("", "Pick up where you left off", url)
    out = {}
    out[ids[0]] = dict(
        subject="You left your copy of %s" % book, preview="It's still here when you're ready.",
        blocks=[
            ["{first_name}, you started getting %s." % book, "Then you stopped right before the last step."],
            ["That's okay. But the problem that sent you to the book didn't stop with you.", cap(b["problem"][0].replace("{first_name}, ", ""))],
            ["I started in Atlanta with a beat machine, Dollar Tree tapes and no team.", "This book is what I needed back then."],
            ["Your copy is still here.", "You could be reading it on your phone tonight."],
            ["It takes about a minute to finish."],
            ["In my next email, I'll show you what's inside %s." % short],
            [back],
            ["— Terrance"],
            ["P.S. If something went wrong at checkout, just reply to this email. I'll help you get it."],
            ["P.P.S. It's a digital copy. Read it on your phone, tablet or computer."],
        ])
    out[ids[1]] = dict(
        subject="What's inside %s" % short, preview="Here's exactly what's waiting for you.",
        blocks=[
            ["{first_name}, why is this still sitting there?", cap(" ".join(x.replace("{first_name}, ", "") for x in b["problem"]))],
            b["amplify"],
            ["Here's what's waiting for you inside %s:" % book],
            ["• " + f for f in b["fixes"]],
            ["Picture the next 30 days with that fixed.", "Fewer guesses. Clear next moves."],
            ["In my next email, I'll send my last note about it."],
            [back],
            ["— Terrance"],
            ["P.S. You can add the full audiobook on the same page."],
            ["P.P.S. Reply with any question about the book. I read every one."],
        ])
    out[ids[2]] = dict(
        subject="Last note about %s" % short, preview="After this, I'll stop asking.",
        blocks=[
            ["{first_name}, this is my last email about %s." % short],
            ["If now is not the time, no hard feelings.", "But the problem doesn't leave when my emails stop."],
            ["I've written 15 books. Six of them are on the music business.", "The people who win with them don't wait for the perfect week. They start with one move."],
            ["If you're ready, your copy is right here."],
            [("", "Get %s" % book, url)],
            ["— Terrance"],
            ["P.S. Not sure it's the right book for where you are? Hit reply and tell me what you're working on. I read every one."],
            ["P.P.S. It's a digital copy, so you can start reading tonight."],
        ])
    return out


if __name__ == "__main__":
    import re, html as H
    allm = {}
    for k in CARTS:
        for sid, e in emails(k).items():
            e["html"] = body(e["blocks"])
            allm[sid] = e
    json.dump({str(k): dict(subject=v["subject"], preview=v["preview"], html=v["html"]) for k, v in allm.items()},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cart_emails.json"), "w"), indent=1)
    for sid, e in allm.items():
        t = H.unescape(re.sub(r"<[^>]+>", " ", e["html"]))
        hits = re.findall(r"\b(free|independent|indie|workshop|training|income|earn|\$\d)", t + " " + e["subject"], re.I)
        print(sid, len(t.split()), hits or "")
