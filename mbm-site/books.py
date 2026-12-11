# Music Biz Manifesto book pages, in the style of trashmantocashman.com/get3 (his pick, Dec 11),
# in MBM's own black and brushed gold. Builds three Raw HTML blocks per paperback order page
# (top letter, after-form close, exit popup) and one block per e-book sales page.
# Copy: winners language, PASTOR, fourth-grade words, his real proof only, prices exactly as they are.
import html, os, json
from brand import seal

CDN = "https://d1yei2z3i6k35z.cloudfront.net/8133091/"
SITE = "https://www.musicbizmanifesto.com"
E = lambda t: html.escape(t, quote=False)

PB_PRICE = "$29.95"
SH = "$9.99"
EB_PRICE = "$19.99"
PRICE_LINE = "Only $29.95 plus $9.99 U.S. shipping and handling"

AUTHOR_LINES = [
    "Has written 15 books, six of them on the music business",
    "Coaches 8-figure business owners",
    "Worked the Crunk Rock sessions at King of Crunk Studios in 2009",
    "Started with a microphone hung from a Pringles can, thumbtacked to his bedroom ceiling",
    "Valedictorian of his class at Full Sail University, 2023",
]

REVIEWS = [
    ("I never thought about what I had to do after my songs were recorded, and I couldn't find anyone to show me how to market my music. Then I got the information I needed, and I started singing at live venues three nights a week this summer.", "Quiesha Farlow", "RnB Soul Entertainment"),
    ("Since I started using what he teaches to promote a song, my phone hasn't stopped ringing with people who want to know who we are. No more waiting on people to listen to my demo; now I'm the one others are calling.", "Jeremy Jonathan", "JJ Productions"),
]

FAQ_PB = [
    ("Is this a real book?", "Yes. A physical {size} paperback copy of {title}, mailed to the address you enter on this page."),
    ("Is there a catch?", "No. You pay $29.95 plus $9.99 U.S. shipping and handling one time, and the book ships to you. No subscription and no recurring charge."),
    ("How much is shipping?", "$9.99 shipping and handling for U.S. addresses. The paperback ships to U.S. addresses only for now. The order form shows your full total before you pay."),
    ("When will it arrive?", "Your book is packed and mailed after your order. You get an email confirmation the moment you order."),
    ("Can I get the e-book and audiobook too?", "Yes. Check the box on the order form to add the e-book and the full audiobook for one payment of $40. You get an email with access right away."),
    ("Who is Terrance Wilburn?", "I'm the author of 15 books, six of them on the music business, and I coach 8-figure business owners. Music Biz Manifesto is my music business growth advisory."),
]

BOOKS = {
"radio": dict(
    title="The Radio Ready Report", short="Radio Ready", sub="The Ultimate Hands-On Guide to Music Business Stardom", size="6×9",
    cover=CDN + "6ab5bdce4439f5.33211790_radio-ready-cover.png", video="P78LLr-4JS8",
    pb_path="/radio-ready-paperback", eb_checkout="/radio-order", guide_path="/radio-ready-free-guide", guide="Radio Ready Scorecard", area="reach",
    h1=["Your Work Is Good. Now Put It In Front Of ", ("The People Who Can Open Doors.", 1)],
    pos="This is not a book about making better music. You already do that. It's about reach: <b>who your work is for, who can open the next door, and the hook that makes the right people stop.</b>",
    letter_h="If Your Work Is Good But The Right People Still Aren't Hearing It, Read Every Word On This Page",
    pain=["You're already moving. People pay for your work. You've put out music you're proud of.",
          "And still, the next door isn't opening as fast as it should. More posts. More promo. Same rooms."],
    turn="Talent opens some doors. Not all of them. You need <b>the right key for the right door.</b>",
    pull=("Making the song was never the hard part. ", "Catching the right fish is."),
    callout="Reach is not about more people. It's about <b>the right people, the right relationships and the right hook.</b> Those can be learned.",
    parts=[("Part I", "Key to the City", "Talent alone doesn't open every door. Learn how radio really works, and why you need the right key for the right city."),
           ("Part II", "Choose to Lose", "Why music that sounds great in the studio still stalls, and how real relationships become your master key. Rapport opens doors talent can't."),
           ("Part III", "Finding the Hook", "Think like a fisherman. Know your exact listener, build the hook for them, and fish where the money is.")],
    pillar_line="This book is the map I wish I had. Not theory. Not hype. <i>A map.</i>",
    discover=[("The right key for the right city.", "Why talent alone doesn't open every door, and what does."),
              ("The master key.", "How real relationships get you into rooms your music can't get into by itself."),
              ("Think like a fisherman.", "How to name the exact listener your work is for and build the hook that catches them."),
              ("Blue water.", "Where to put your music so it reaches people who actually pay."),
              ("How radio really works behind the curtain.", "What happens after you hand in your music, and who decides."),
              ("The day I turned in my demo.", "What it taught me, and what I'd do different today."),
              ("The two paths every artist chooses between.", "And why one of them keeps you waiting."),
              ("Why rapport is the master key to the industry.", "How better questions build relationships that last.")],
    is_for=["Your work is good, people already pay for it, and you want it to reach more of the right buyers",
            "You're done spending on promo that reaches the wrong people",
            "You want to know who can open the next door, and how to earn their time",
            "You want plain steps, not hype",
            "You act on what you read"],
    not_for=["You're looking for a viral trick or a shortcut",
             "You think talent alone will carry you",
             "You collect books to feel busy and never use them",
             "You'd rather wait on a co-sign than build relationships yourself"],
    ps="If you skipped to the bottom, here's the whole page in three lines. Your work is good. Reach is about the right people, the right relationships and the right hook. The Radio Ready Report shows you all three, for $29.95 plus shipping.",
    pps="The music you have right now has already reached the people it's going to reach on its own. The next room opens when you change how you get there.",
    popup_h="Before You Go, Score Your Reach.", popup_p="The Radio Ready Scorecard shows what's missing before you spend another dollar on promotion: ownership, relationships, your hook and your listener.",
    eb_h=["Your Work Is Good. Now Put It In Front Of ", ("The People Who Can Open Doors.", 1)],
),
"mega": dict(
    title="The Mega Manual on Music Marketing", short="Mega Manual", sub="The Complete Playbook for Selling Your Music From Home", size="6×9",
    cover=CDN + "6ab5bdce36acb0.17880552_mega-manual-cover.png", video=None,
    pb_path="/mega-manual-paperback", eb_checkout="/music-marketing-checkout", guide_path="/mega-manual-free-guide", guide="Music Marketing Quick Plan", area="marketing",
    h1=["Every Post Should Have A Job. ", ("Here's How To Make Every Offer Sell.", 1)],
    pos="This is not a book about posting more. You already work hard. It's about <b>marketing that moves buyers: one message, one offer and one next step.</b>",
    letter_h="If Your Posts Get Attention But Not Enough Sales, Read Every Word On This Page",
    pain=["You're already moving. You post, you show up, and people know your name.",
          "But attention isn't the same as sales. Likes come in. Buyers don't, not at the rate they should."],
    turn="Making great music is not the same as making money. <b>Marketing is simple. It's just not easy.</b>",
    pull=("Making great music is not the same ", "as making money."),
    callout="Name the problem your buyer has. Show them what it costs to stay stuck. Show them how you help. <b>Then make one clear offer.</b>",
    parts=[("Part 1", "The Swipe File", "Fifteen of my best sales letters. Take the words, drop in your own offer, and send."),
           ("Report 1", "Radio Ready Report", "How the business and the audience side really work, so you stop knocking on the wrong doors."),
           ("Report 2", "High-Ticket Secrets", "How to price your music and sell it for what it's worth, with confidence.")],
    pillar_line="Everything I use to sell, in one place. Not theory. <i>A playbook.</i>",
    discover=[("My swipe file.", "The 15 sales letters I've used to sell courses, books, bundles and coaching. Drop in your own offer and send."),
              ("How the business really works.", "The Radio Ready Report, built right in, so you know which doors to knock on."),
              ("Selling for what you're worth.", "The High-Ticket principles for pricing your work with confidence."),
              ("The best of the whole series.", "Key lessons from Surviving the Music Business, 12 Producer Secrets and the Six-Figure Home Recording Blueprint."),
              ("Fifteen sales letters you can adapt.", "Your offer, my structure, sent today."),
              ("How the audience side really works.", "So every post has a job."),
              ("The music behind the money.", "From 12 Producer Secrets."),
              ("How to build it all from home.", "With the setup you already have.")],
    is_for=["People already know your name and you want more of that attention to turn into sales",
            "You want one message and one offer, not ten",
            "You want real sales letters you can use this week",
            "You want plain steps, not hype",
            "You act on what you read"],
    not_for=["You want a trend to chase instead of a message to own",
             "You'd rather post and hope than make an offer",
             "You collect books to feel busy and never use them",
             "You think selling is beneath your music"],
    ps="If you skipped to the bottom, here's the whole page in three lines. Attention is not sales. One message, one offer and one next step turn it into sales. The Mega Manual gives you the playbook and 15 sales letters, for $29.95 plus shipping.",
    pps="The posts you're making right now have already sold what they're going to sell. The next sale comes from the next clear offer.",
    popup_h="Before You Go, Score Your Marketing.", popup_p="The Music Marketing Quick Plan shows whether your posts have a job: your message, your offer and your next step.",
    eb_h=["Every Post Should Have A Job. ", ("Here's How To Make Every Offer Sell.", 1)],
),
"surviving": dict(
    title="Surviving the Music Business", short="Surviving", sub="Take Back Control of Your Music Career and Build It on Your Terms", size="6×9",
    cover=CDN + "6ab5bdce414780.63765170_surviving-cover.png", video=None,
    pb_path="/surviving-paperback", eb_checkout="/surviving-checkout", guide_path="/surviving-free-guide", guide="Ownership Audit", area="ownership",
    h1=["Own What You Make. ", ("Protect The Asset Before You Build On It.", 1)],
    pos="This is not a book about getting a deal. You're already building. It's about <b>owning the work, learning the business and building something nobody can take from you.</b>",
    letter_h="If You're Building Fast But Aren't Sure What's In Your Name, Read Every Word On This Page",
    pain=["You're already moving. The work is out there. People pay for it.",
          "But growth hides weak spots. A split nobody signed. Files in five places. Buyers you can only reach through a platform you don't own."],
    turn="Fame and ownership are not the same thing. <b>The way you do anything is the way you do everything.</b>",
    pull=("The way you do anything ", "is the way you do everything."),
    callout="Own the work. Understand the business. <b>Build something nobody can take from you.</b>",
    parts=[("Chapter 1", "Key to the City", "Imagine holding the key to the city and walking into the wrong town. Learn where your talent actually opens doors."),
           ("Chapter 2", "What's in the Bag", "Cheap gear and shortcuts won't carry you. The way you do anything is the way you do everything."),
           ("Chapter 3", "Watch the Hook", "Stop guessing what other people want. Find your own style, and write from the chorus out.")],
    pillar_line="The business side, in plain words. Not theory. <i>A blueprint.</i>",
    discover=[("The key to the city.", "Why the right key matters more than raw talent, and why most people carry theirs to the wrong town."),
              ("What you put in the bag.", "Why the way you do anything is the way you do everything, and how to raise your standard from right where you are."),
              ("Watch out for the hook.", "Why a hook is less about the words and more about how they're said, and why pros start with the chorus."),
              ("The tiny mindset shift.", "The decision that turns big talk into action and makes everything else possible."),
              ("The habit that separates pros.", "From people who stay in the bedroom."),
              ("How to write from the chorus out.", "The order pros use."),
              ("Why you need your own style first.", "Before you need a bigger following."),
              ("What I learned as an artist and producer.", "So you don't pay the same price I did.")],
    is_for=["You're already building, and you want what you make to stay in your name",
            "You want to understand the business side in plain words",
            "You want your own style, not a copy of somebody else's",
            "You want plain steps, not hype",
            "You act on what you read"],
    not_for=["You're waiting on a deal to make the decisions for you",
             "You'd rather chase fame than own the work",
             "You collect books to feel busy and never use them",
             "You think paperwork can wait until later"],
    ps="If you skipped to the bottom, here's the whole page in three lines. Fame and ownership are not the same thing. Own the work, learn the business, build something nobody can take from you. Surviving the Music Business shows you how, for $29.95 plus shipping.",
    pps="Every month you grow without your paperwork in order, you have more to lose. Fix it while it's small.",
    popup_h="Before You Go, Check What You Own.", popup_p="The Ownership Audit shows where you stand on masters, publishing, files and your buyer list, and what to protect first.",
    eb_h=["Own What You Make. ", ("Protect The Asset Before You Build On It.", 1)],
),
"ht": dict(
    title="High-Ticket Music Business Secrets", short="High-Ticket", sub="The Ultimate Guide to Selling Your Music for What It's Worth", size="8.5×11",
    cover=CDN + "6ab5bdce3422f0.74680311_high-ticket-cover.png", video=None,
    pb_path="/high-ticket-paperback", eb_checkout="/high-ticket-checkout", guide_path="/high-ticket-free-guide", guide="Music Pricing + Dream Buyer Worksheet", area="pricing",
    h1=["Your Work Got Better. ", ("Your Price Should Too.", 1)],
    pos="This is not a book about charging more and hoping. You already deliver. It's about <b>a signature sound, a dream buyer and a price you can say out loud without flinching.</b>",
    letter_h="If Your Price Is Still Set For Last Year's Buyer, Read Every Word On This Page",
    pain=["You're already moving. Your work got better. Your buyers changed.",
          "But your price didn't. Maybe you've even dropped it before anybody asked. I have."],
    turn="If you don't know what your work is worth, the market decides for you. <b>And the market always picks the lowest number.</b>",
    pull=("Fame is rented. ", "Money is freedom."),
    callout="Build a sound people know you for. Know exactly who your best buyer is. <b>Set a price you can say out loud without flinching.</b>",
    parts=[("Secret 2", "Signature Sound", "Commit to one signature sound and one lane people can recognize. That's what they pay a premium for."),
           ("Secret 6", "Dream Buyers", "Attract your dream buyers by solving a real problem and going where they already are."),
           ("Secret 7", "Be a Finisher", "Most people never finish. Become a finisher, and the door is wide open for you.")],
    pillar_line="How to sell your work for what it's worth. Not theory. <i>A plan.</i>",
    discover=[("Your signature sound.", "Why one sound people recognize is what they pay a premium for."),
              ("Get out of your own way.", "Why it's not the gear. It's the network and how you sell yourself."),
              ("Fame is rented, money is freedom.", "How to chase income instead of applause."),
              ("Your dream buyers.", "How to solve a real problem for them and go where they already are."),
              ("How to get honest about where you are.", "Right now, before you set a price."),
              ("How to pick one lane and own it.", "Why one sound beats doing everything."),
              ("Your 30-day high-ticket action plan.", "One step a day."),
              ("A pricing cheat sheet.", "So you stop pricing from fear.")],
    is_for=["Your work got better and your price hasn't caught up",
            "You want buyers who already pay for value",
            "You want one lane people know you for",
            "You want plain steps and a 30-day plan, not hype",
            "You act on what you read"],
    not_for=["You want to win by being the cheapest",
             "You'd rather chase applause than income",
             "You collect books to feel busy and never use them",
             "You never finish what you start, and you're fine with that"],
    ps="If you skipped to the bottom, here's the whole page in three lines. Your work got better. Your price should too. High-Ticket Music Business Secrets shows you the sound, the buyer and the price, with a 30-day plan, for $29.95 plus shipping.",
    pps="Every sale you make at last year's price is a sale you can't get back. Set the right price before the next one.",
    popup_h="Before You Go, Check Your Price.", popup_p="The Music Pricing + Dream Buyer Worksheet shows whether your price fits the buyer you have now.",
    eb_h=["Your Work Got Better. ", ("Your Price Should Too.", 1)],
),
"six": dict(
    title="The Six-Figure Home Recording Blueprint", short="Six-Figure", sub="Build a Music Career From Your Bedroom", size="6×9",
    cover=CDN + "6ab5bdce32fc31.36941507_six-figure-cover.png", video=None,
    pb_path="/six-figure-paperback", eb_checkout="/six-figure-checkout", guide_path="/six-figure-free-guide", guide="$100 Home Studio Starter Checklist", area="production",
    h1=["The Gear Was Never The Limit. ", ("Finishing Is.", 1)],
    pos="This is not a book about buying more gear. You already make the work. It's about <b>a setup that delivers, a plan before every session and a release that ships on time.</b>",
    letter_h="If New Tools Keep Slowing Down Your Next Release, Read Every Word On This Page",
    pain=["You're already moving. You make the work. People pay for it.",
          "But new tools feel like growth. And when delivery slips, launches slip. Buyers notice."],
    turn="What has been missing was never the gear. <b>It was a plan.</b>",
    pull=("What has been missing was never the gear. ", "It was a plan."),
    callout="Effort beats equipment nearly every time. <b>Plan the session, finish the work, ship it on time.</b>",
    parts=[("Chapter 3", "The Right Tools Mindset", "Buy low, sell high. Get tools that make you sound like a pro before you spend big."),
           ("Chapter 4", "A Studio for Almost Nothing", "An interface, a microphone, headphones and a closet vocal booth. That's your core setup."),
           ("Chapter 6", "Marketing Foundations", "Marketing is just selling. Know your message, your marketplace and your market.")],
    pillar_line="How to deliver at a high level from home. Not theory. <i>A blueprint.</i>",
    discover=[("The right tools mindset.", "Buy low, sell high. How to get tools that make you sound like a pro without spending big."),
              ("A home studio for almost nothing.", "An interface, a microphone, headphones and a closet full of clothes for a vocal booth."),
              ("Marketing, stripped down.", "The message, the marketplace and the market, so marketing never confuses you again."),
              ("The pre-production secret.", "The planning step most people skip, and how it saves you time and money on every project."),
              ("How a Pringles-can microphone became a career.", "My story, start to finish."),
              ("The five wealth principles of prosperity in music.", "And how to use them."),
              ("Why effort beats equipment.", "Nearly every time."),
              ("How to protect your work.", "And play the long game.")],
    is_for=["You make the work and you want every release to ship on time",
            "You want a setup that delivers, not a wish list",
            "You want a plan before every session",
            "You want plain steps, not hype",
            "You act on what you read"],
    not_for=["You think the next piece of gear will fix it",
             "You'd rather shop than finish",
             "You collect books to feel busy and never use them",
             "You skip planning and hope the session works out"],
    ps="If you skipped to the bottom, here's the whole page in three lines. The gear was never the limit. Finishing is. The Six-Figure Home Recording Blueprint shows you the setup, the plan and how to ship on time, for $29.95 plus shipping.",
    pps="Every tool you buy before you finish is a release you didn't ship. Finish one thing this week.",
    popup_h="Before You Go, Check Your Setup.", popup_p="The $100 Home Studio Starter Checklist shows what you really need to deliver, and what you can skip.",
    eb_h=["The Gear Was Never The Limit. ", ("Finishing Is.", 1)],
),
"ps": dict(
    title="12 Producer Secrets", short="12 Producer Secrets", sub="The Ultimate Guide to Producing Yourself to Success", size="8.5×11",
    cover=CDN + "6ab5bdce4354d4.56004311_producer-secrets-cover.png", video=None,
    pb_path="/producer-secrets-paperback", eb_checkout="/12producersecrets-checkout", guide_path="/producer-secrets-free-guide", guide="Producer Fundamentals Cheat Sheet", area="craft",
    h1=["Know Why The Hits Work, ", ("And Stop Guessing On The Next One.", 1)],
    pos="This is not a book about buying another plugin. You already make records. It's about <b>knowing what the notes are doing, so you build chords and progressions on purpose.</b>",
    letter_h="If Your Work Sounds Almost Finished, Read Every Word On This Page",
    pain=["You're already moving. You make records. People pay for them.",
          "But a preset can make your beat sound better. It can't tell you why it works. And almost finished doesn't get the price finished work gets."],
    turn="Tools change every year. <b>Knowing why the music works goes with you everywhere.</b>",
    pull=("Train your ear. ", "It's the real instrument."),
    callout="Hum first. Theorize after. <b>Know what the notes are doing, and the next hit stops being a guess.</b>",
    parts=[("Secrets 1–2", "The Alphabet of Music", "Notes, timbre, tone, scales, degrees and intervals. Learn to measure the distance between notes."),
           ("Secrets 5–9", "Chords That Move", "Deceptive resolutions, secondary dominants, closely related keys and chromatic approach chords."),
           ("Secrets 10–12", "Reharmonize", "Interpolated chords, the major II7 and Greek mode substitution to give a simple progression new color.")],
    pillar_line="The music under the money, in plain words. Not theory for theory's sake. <i>Craft.</i>",
    discover=[("Music as an alphabet.", "Notes, timbre, tone and scales, explained in plain words."),
              ("Degrees and intervals.", "How to measure the distance between notes and hear where the music wants to go."),
              ("Chords that move.", "Secondary dominants, deceptive resolutions and chromatic approach chords that pull the listener forward."),
              ("Your ear is the real instrument.", "Hum first, theorize after."),
              ("Guitar chord shapes and fingerings.", "So you can play what you hear."),
              ("How to improvise over a progression.", "Step by step."),
              ("Closely related keys.", "Where to go next, on purpose."),
              ("No-cost tools to practice it all.", "Ardour, Audacity, LMMS and MuseScore.")],
    is_for=["You make records and you want to know why the hits work",
            "You're done buying plugins to fix a knowledge problem",
            "You want to build chords and progressions on purpose",
            "You want plain words, not a music school lecture",
            "You act on what you read"],
    not_for=["You think the next preset will fix it",
             "You'd rather copy than understand",
             "You collect books to feel busy and never use them",
             "You never practice what you learn"],
    ps="If you skipped to the bottom, here's the whole page in three lines. A preset can't tell you why it works. Knowing what the notes are doing turns almost finished into finished. 12 Producer Secrets shows you, in plain words, for $29.95 plus shipping.",
    pps="Every record you guess on is a record you can't repeat. Learn why it works, and you can.",
    popup_h="Before You Go, Check Your Craft.", popup_p="The Producer Fundamentals Cheat Sheet shows the theory under your tracks on one page, and the one skill to sharpen this week.",
    eb_h=["Know Why The Hits Work, ", ("And Stop Guessing On The Next One.", 1)],
),
}

FONT_LINK = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;1,9..144,600&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

CSS = r"""
.mbb{--ink:#221D12;--ink2:#5C5646;--cream:#F7F1E2;--cream2:#FBF8F1;--cream3:#F3EBDA;--dark:#100D08;--dark2:#1A150D;--gold:#D4AF37;--gold2:#B8923D;--goldlo:#9A7623;--goldhi:#F3E2A6;--line:rgba(212,175,55,.28);
font-family:Montserrat,"Helvetica Neue",Arial,sans-serif;color:var(--cream);background:var(--dark);line-height:1.6;-webkit-font-smoothing:antialiased;text-align:left;overflow:hidden}
.mbb *{box-sizing:border-box}.mbb a{color:inherit;text-decoration:none}.mbb p{margin:0 0 1em}.mbb img{max-width:100%;display:block}
.mbb .w{max-width:1120px;margin:0 auto;padding:0 24px}.mbb .n{max-width:720px;margin:0 auto;padding:0 24px}
.mbb .serif{font-family:Fraunces,Georgia,serif;font-weight:650;letter-spacing:-.01em}
.mbb .gi{font-style:italic;background:linear-gradient(100deg,#B8923D,#F3E2A6 45%,#D4AF37 70%,#B8923D);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:mbbShine 7s ease-in-out infinite}
.mbb .light .gi,.mbb .light2 .gi,.mbb .order .gi{background-image:linear-gradient(100deg,#7A5A12,#B8923D 45%,#9A7623 70%,#7A5A12)}
@keyframes mbbShine{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
.mbb .kick{font-weight:600;font-size:12px;letter-spacing:.32em;text-transform:uppercase;color:var(--gold2);margin:0 0 18px}
.mbb .top{border-bottom:1px solid rgba(212,175,55,.22);text-align:center;padding:14px 16px;font-family:Fraunces,Georgia,serif;font-weight:650;font-size:15px;color:var(--cream)}
.mbb .top i{color:var(--gold);font-weight:600}
.mbb .hero{background:radial-gradient(1200px 500px at 50% -10%,rgba(212,175,55,.14),transparent 60%),var(--dark);padding:46px 0 34px;text-align:center}
.mbb .hero h1{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(32px,5vw,50px);line-height:1.14;color:var(--cream);max-width:900px;margin:0 auto 18px}
.mbb .hero .sub{color:#CFC5AB;font-size:18px;max-width:720px;margin:0 auto}
.mbb .vid{position:relative;max-width:640px;margin:30px auto 0;border:1px solid rgba(212,175,55,.45);border-radius:6px;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 6px rgba(212,175,55,.06);background:#000;aspect-ratio:16/9;cursor:pointer;overflow:visible}
.mbb .vid img{width:100%;height:100%;object-fit:cover;border-radius:6px;opacity:.86}
.mbb .vid .pill{z-index:3;position:absolute;left:50%;top:-16px;transform:translateX(-50%);white-space:nowrap;background:linear-gradient(110deg,#9A7623,#F3E2A6 50%,#B8923D);color:#231A03;font-weight:700;font-size:11px;letter-spacing:.18em;text-transform:uppercase;padding:9px 18px;border-radius:30px;box-shadow:0 8px 24px rgba(0,0,0,.4)}
.mbb .vid .play{z-index:2;position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:linear-gradient(135deg,#F3E2A6,#B8923D);box-shadow:0 10px 30px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;transition:transform .3s}
.mbb .vid:hover .play{transform:scale(1.08)}
.mbb .vid .play:before{content:"";border-left:22px solid #231A03;border-top:14px solid transparent;border-bottom:14px solid transparent;margin-left:6px}
.mbb .vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:6px}
.mbb .buy{max-width:780px;margin:34px auto 0;border:1px solid rgba(212,175,55,.38);border-radius:8px;background:linear-gradient(180deg,rgba(212,175,55,.08),rgba(212,175,55,.02));display:grid;grid-template-columns:220px 1fr;gap:28px;align-items:center;padding:26px 30px;text-align:left}
.mbb .buy img{width:100%;filter:drop-shadow(0 24px 34px rgba(0,0,0,.55));transform:rotate(-2deg);animation:mbbFloat 7s ease-in-out infinite}
@keyframes mbbFloat{0%,100%{transform:rotate(-2deg) translateY(0)}50%{transform:rotate(-2deg) translateY(-8px)}}
.mbb .buy h2{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:30px;line-height:1.15;color:var(--cream);margin:0 0 10px}
.mbb .buy p{color:#CFC5AB;font-size:15.5px}
.mbb .btn{display:inline-block;text-align:center;background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%);background-size:220% 100%;color:#231A03!important;font-weight:800;font-size:14px;letter-spacing:.14em;text-transform:uppercase;padding:17px 26px;border-radius:4px;box-shadow:0 14px 34px rgba(212,175,55,.22);transition:background-position .6s,transform .3s,box-shadow .3s;cursor:pointer}
.mbb .btn:hover{background-position:100% 0;transform:translateY(-2px);box-shadow:0 20px 44px rgba(212,175,55,.32)}
.mbb .btn small{display:block;font-weight:600;font-size:11px;letter-spacing:.04em;text-transform:none;margin-top:4px;color:#3B2E0A}
.mbb .buy .btn{display:block;width:100%}
.mbb .pl{font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:#98917E;margin-top:12px;font-weight:600}
.mbb .proof{text-align:center;color:#CFC5AB;font-size:15px;max-width:760px;margin:26px auto 0}
.mbb .proof b{color:var(--gold)}.mbb .stars{color:var(--gold);letter-spacing:3px;margin-right:8px}
.mbb .pos{text-align:center;color:#CFC5AB;font-size:16px;max-width:680px;margin:22px auto 0}.mbb .pos b{color:var(--cream)}
.mbb .light{background:var(--cream2);color:var(--ink);padding:84px 0}
.mbb .light2{background:var(--cream3);color:var(--ink);padding:84px 0;border-top:1px solid #E7DCC4}
.mbb .light h2,.mbb .light2 h2{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(30px,4.4vw,48px);line-height:1.12;color:var(--ink);margin:0 0 26px}
.mbb .light p,.mbb .light2 p{color:var(--ink2);font-size:17px}.mbb .light p b,.mbb .light2 p b{color:var(--ink)}
.mbb .lead{font-size:20px!important;color:var(--ink)!important;font-weight:500}
.mbb .pq{border-left:3px solid var(--gold2);padding:6px 0 6px 24px;margin:30px 0;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:600;font-size:clamp(22px,2.6vw,28px);line-height:1.35;color:var(--ink)}
.mbb .pq span{color:#9A7623}
.mbb .co{border-left:3px solid var(--gold2);background:linear-gradient(90deg,#F5ECDC,#FBF8F1);padding:24px 28px;margin:30px 0;font-size:17.5px;color:var(--ink);border-radius:0 6px 6px 0}
.mbb .sig{font-family:Fraunces,Georgia,serif;font-style:italic;font-size:30px;color:var(--ink);margin:30px 0 2px}
.mbb .sigt{font-size:11.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold2);font-weight:600}
.mbb .inside{display:grid;grid-template-columns:1fr 1.15fr;gap:64px;align-items:center}
.mbb .inside img{max-width:330px;margin:0 auto;filter:drop-shadow(0 34px 44px rgba(60,40,10,.28))}
.mbb .rule{width:90px;height:2px;background:linear-gradient(90deg,var(--gold2),transparent);margin:6px 0 22px}
.mbb .pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:26px 0 30px}
.mbb .pillars div{border-top:1px solid #DCCFB2;padding-top:16px}
.mbb .pillars small{display:block;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:600;margin-bottom:4px}
.mbb .pillars h4{font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:600;font-size:19px;color:#9A7623;margin:0 0 8px}
.mbb .pillars p{font-size:14px!important;line-height:1.55}
.mbb .center{text-align:center}
.mbb .cards{display:grid;grid-template-columns:1fr 1fr;gap:20px;max-width:880px;margin:34px auto 38px;text-align:left}
.mbb .card{background:#fff;border:1px solid #EDE4D1;border-radius:6px;padding:24px 26px 22px 62px;position:relative;box-shadow:0 10px 30px rgba(60,40,10,.05);color:var(--ink2);font-size:15.5px;line-height:1.55;transition:transform .35s,box-shadow .35s}
.mbb .card:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(60,40,10,.1)}
.mbb .card b{color:var(--ink)}
.mbb .card:before{content:"✓";position:absolute;left:22px;top:23px;width:24px;height:24px;border-radius:50%;background:linear-gradient(135deg,#F3E2A6,#B8923D);color:#231A03;font-size:13px;font-weight:800;display:flex;align-items:center;justify-content:center}
.mbb .fit{display:grid;grid-template-columns:1fr 1fr;gap:22px;max-width:880px;margin:34px auto 38px;text-align:left}
.mbb .fit>div{background:#fff;border-radius:6px;padding:30px 32px;box-shadow:0 10px 30px rgba(60,40,10,.06);border-top:3px solid #E6DCC6}
.mbb .fit>div.yes{border-top-color:var(--gold2)}
.mbb .fit h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:21px;color:var(--ink);margin:0 0 16px}
.mbb .fit ul{list-style:none;margin:0;padding:0}.mbb .fit li{position:relative;padding:0 0 14px 26px;color:var(--ink2);font-size:15.5px;line-height:1.5}
.mbb .fit .yes li:before{content:"✓";position:absolute;left:0;color:#9A7623;font-weight:800}
.mbb .fit .no li:before{content:"✕";position:absolute;left:0;color:#B6AC95}
.mbb .darks{background:radial-gradient(900px 400px at 50% 0,rgba(212,175,55,.10),transparent 60%),var(--dark);padding:84px 0;border-top:1px solid rgba(212,175,55,.18)}
.mbb .darks h2{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(30px,4.4vw,48px);line-height:1.12;color:var(--cream);margin:0 0 22px}
.mbb .darks p{color:#CFC5AB;font-size:17px}
.mbb .why{display:grid;grid-template-columns:260px 1fr;gap:46px;align-items:start}
.mbb .why .seal{max-width:260px}
.mbb .mb-seal-svg{width:100%;height:auto;display:block}.mbb .mb-spin{transform-origin:50% 50%;transform-box:fill-box;animation:mbbSpin 70s linear infinite}@keyframes mbbSpin{to{transform:rotate(360deg)}}
.mbb .why ul{list-style:none;padding:0;margin:18px 0}.mbb .why li{position:relative;padding:0 0 12px 26px;color:#CFC5AB;font-size:16px}
.mbb .why li:before{content:"◆";position:absolute;left:0;color:var(--gold);font-size:11px;top:5px}
.mbb .cmp{display:flex;gap:16px;align-items:center;margin:26px 0}
.mbb .cmp div{border:1px solid rgba(212,175,55,.35);border-radius:6px;padding:14px 20px;text-align:center}
.mbb .cmp .a{font-family:Fraunces,Georgia,serif;font-size:30px;color:#7A7059;text-decoration:line-through}
.mbb .cmp .b{font-family:Fraunces,Georgia,serif;font-size:30px;color:var(--gold)}
.mbb .cmp small{display:block;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#98917E}
.mbb .revs{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:30px 0 0}
.mbb .rev{background:#fff;border-radius:6px;padding:26px 28px;box-shadow:0 10px 30px rgba(60,40,10,.06)}
.mbb .rev .st{color:var(--gold2);letter-spacing:3px;margin-bottom:10px}
.mbb .rev p{font-size:15.5px!important;font-style:italic}
.mbb .rev small{display:block;font-size:11.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold2);font-weight:700}
.mbb .rev small i{display:block;font-style:normal;letter-spacing:.06em;text-transform:none;color:#98917E;font-weight:500;margin-top:2px}
.mbb .order{background:var(--cream2);color:var(--ink);padding:70px 0 10px;text-align:center;border-top:1px solid #E7DCC4}
.mbb .order h2{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(30px,4vw,44px);color:var(--ink);margin:0 0 12px}
.mbb .order p{color:var(--ink2);font-size:16.5px;max-width:620px;margin:0 auto 6px}
.mbb .secure{display:flex;align-items:center;justify-content:center;gap:14px;margin:6px auto 0;max-width:560px;border:1px solid #E1D4B8;background:#fff;border-radius:6px;padding:14px 18px;color:var(--ink)}
.mbb .secure b{font-size:13px;letter-spacing:.18em}.mbb .secure span{display:block;font-size:12.5px;color:var(--ink2)}
.mbb .lock{width:38px;height:38px;flex:0 0 38px;border-radius:50%;background:linear-gradient(135deg,#F3E2A6,#B8923D);display:flex;align-items:center;justify-content:center;color:#231A03;font-size:18px}
.mbb .faq{max-width:760px;margin:30px auto 0;text-align:left}
.mbb .faq details{background:#fff;border:1px solid #EDE4D1;border-radius:6px;margin:0 0 12px;padding:0 22px;transition:box-shadow .3s}
.mbb .faq details[open]{box-shadow:0 12px 30px rgba(60,40,10,.08)}
.mbb .faq summary{cursor:pointer;list-style:none;padding:18px 26px 18px 0;font-weight:600;color:var(--ink);position:relative;font-size:16px}
.mbb .faq summary::-webkit-details-marker{display:none}
.mbb .faq summary:after{content:"+";position:absolute;right:0;top:14px;font-size:22px;color:var(--gold2);transition:transform .3s}
.mbb .faq details[open] summary:after{transform:rotate(45deg)}
.mbb .faq details p{padding:0 0 18px;margin:0;color:var(--ink2);font-size:15.5px}
.mbb .final ul{list-style:none;padding:0;margin:20px auto 26px;display:inline-block;text-align:left}
.mbb .final li{padding:0 0 10px 28px;position:relative;color:var(--cream);font-size:16.5px}
.mbb .final li:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:800}
.mbb .pps{max-width:720px;margin:44px auto 0;text-align:left;color:#CFC5AB;font-size:16px}
.mbb .pps b{color:var(--gold)}
.mbb .foot{border-top:1px solid rgba(212,175,55,.18);padding:34px 24px 40px;text-align:center;color:#8C846F;font-size:12.5px}
.mbb .foot .brand{font-family:Fraunces,Georgia,serif;font-size:16px;color:var(--cream);margin-bottom:10px}.mbb .foot .brand i{color:var(--gold)}
.mbb .foot a{color:#B3AA92;margin:0 8px}
.mbb .rv{opacity:1}
html.mbb-js .mbb .rv{opacity:0;transform:translateY(28px);transition:opacity 1s cubic-bezier(.2,.7,.2,1),transform 1s cubic-bezier(.2,.7,.2,1)}
html.mbb-js .mbb .rv.in{opacity:1;transform:none}
html.mbb-js .mbb .rv[data-d="1"]{transition-delay:.12s}html.mbb-js .mbb .rv[data-d="2"]{transition-delay:.24s}html.mbb-js .mbb .rv[data-d="3"]{transition-delay:.36s}
@media (max-width:820px){.mbb .buy{grid-template-columns:1fr;text-align:center;padding:24px 20px}.mbb .buy img{max-width:170px;margin:0 auto}
.mbb .inside,.mbb .why{grid-template-columns:1fr;gap:30px}.mbb .why .seal{max-width:200px;margin:0 auto}
.mbb .pillars,.mbb .cards,.mbb .fit,.mbb .revs{grid-template-columns:1fr}.mbb .light,.mbb .light2,.mbb .darks{padding:60px 0}
.mbb .hero{padding:34px 0 26px}.mbb .hero .sub{font-size:16.5px}.mbb .cmp{flex-wrap:wrap}}
@media (prefers-reduced-motion:reduce){.mbb *{animation:none!important;transition:none!important}html.mbb-js .mbb .rv{opacity:1;transform:none}}
"""

JS = r"""<script>(function(){var d=document.documentElement;d.classList.add('mbb-js');
function show(){var els=document.querySelectorAll('.mbb .rv:not(.in)');if(!('IntersectionObserver' in window)){for(var i=0;i<els.length;i++)els[i].classList.add('in');return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px',threshold:.06});
for(var j=0;j<els.length;j++)io.observe(els[j])}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show);else show();
/* If the page's own code redraws a block, its new parts get watched too. */
window.addEventListener('load',show);setTimeout(show,2500);setTimeout(show,6000);
setTimeout(function(){var h=document.querySelectorAll('.mbb .hero .rv');for(var k=0;k<h.length;k++)h[k].classList.add('in')},1600);
document.addEventListener('click',function(ev){var v=ev.target.closest&&ev.target.closest('.mbb .vid');if(v&&!v.querySelector('iframe')){var f=document.createElement('iframe');f.src='https://www.youtube.com/embed/'+v.getAttribute('data-v')+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;v.appendChild(f);var p=v.querySelector('.play');if(p)p.style.display='none';return}
var a=ev.target.closest&&ev.target.closest('a[href^="#mbf-order"]');if(!a)return;var t=document.getElementById('mbf-order');if(!t)return;ev.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});
setTimeout(function(){var f=document.querySelector('input[name="first_name"],input[type="email"],input');if(f)f.focus({preventScroll:true})},800)});
})();</script>"""


def h1(parts):
    out = ""
    for p in parts:
        out += ('<span class="gi">%s</span>' % E(p[0])) if isinstance(p, tuple) else E(p)
    return out


def cta(label, href="#mbf-order", line=PRICE_LINE):
    return f'<div class="center rv"><a class="btn" href="{href}">{E(label)}</a><div class="pl">{E(line)}</div></div>'


def video(b):
    if not b.get("video"):
        return ""
    v = b["video"]
    return (f'<div class="vid rv" data-v="{v}" role="button" aria-label="Play the video"><span class="pill">Make sure your sound is on</span>'
            f'<img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span></div>')


def letter(b):
    paras = "".join(f"<p>{E(p)}</p>" for p in b["pain"])
    return f"""<section class="light"><div class="n">
<p class="kick rv">A letter from Terrance Wilburn</p>
<h2 class="rv">{E(b['letter_h'])}</h2>
<p class="lead rv">Let me guess.</p>
<div class="rv">{paras}</div>
<p class="rv">{b['turn']}</p>
<div class="pq rv">{E(b['pull'][0])}<span>{E(b['pull'][1])}</span></div>
<p class="rv">I didn't start with a label or a team. I started with a microphone hung from a Pringles can, thumbtacked to my bedroom ceiling. No permission. I learned this business the slow, expensive way.</p>
<p class="rv">In 2009 I worked the Crunk Rock sessions at King of Crunk Studios. Today I've written <b>15 books, six of them on the music business,</b> and I coach <b>8-figure business owners.</b></p>
<div class="co rv">{b['callout']}</div>
<p class="rv">I put what I learned into <b>{E(b['title'])}</b> so you don't have to pay the price I did. Read it. Use it. Take action today.</p>
<div class="sig rv">Terrance Wilburn</div><div class="sigt rv">Author, {E(b['title'])}</div>
</div></section>"""


def inside(b, href, label, line):
    pil = "".join(f'<div><small>{E(a)}</small><h4>{E(t)}</h4><p>{E(d)}</p></div>' for a, t, d in b["parts"])
    return f"""<section class="light2"><div class="w inside">
<div class="rv"><img src="{b['cover']}" alt="{E(b['title'])} by Terrance Wilburn" loading="lazy"></div>
<div><p class="kick rv">Inside the book</p><h2 class="rv">{E(b['title'])}</h2><div class="rule"></div>
<p class="lead rv">{b['pillar_line']}</p><div class="pillars rv" data-d="1">{pil}</div>
<div class="rv" style="text-align:left"><a class="btn" href="{href}">{E(label)}</a><div class="pl">{E(line)}</div></div></div>
</div></section>"""


def discover(b, href, label, line):
    cards = "".join(f'<div class="card rv"><b>{E(a)}</b> {E(t)}</div>' for a, t in b["discover"])
    return f"""<section class="light"><div class="w center">
<p class="kick rv">What you will discover</p><h2 class="rv">Here's A Look At What's Inside...</h2>
<div class="cards">{cards}</div>{cta(label, href, line)}</div></section>"""


def fit(b, href, label, line):
    y = "".join(f"<li>{E(i)}</li>" for i in b["is_for"])
    n = "".join(f"<li>{E(i)}</li>" for i in b["not_for"])
    return f"""<section class="light2"><div class="w center">
<p class="kick rv">Be honest with yourself</p><h2 class="rv">This Book Is Not For Everyone</h2>
<div class="fit"><div class="yes rv"><h3>This book IS for you if...</h3><ul>{y}</ul></div>
<div class="no rv" data-d="1"><h3>This book is NOT for you if...</h3><ul>{n}</ul></div></div>
{cta("I'm ready. Send me the book" if href.startswith('#') else label, href, line)}</div></section>"""


def why(b, href, label, line, price):
    li = "".join(f"<li>{E(i)}</li>" for i in AUTHOR_LINES)
    return f"""<section class="darks"><div class="w why">
<div class="seal rv">{seal("bk", ring_text="MUSIC BIZ MANIFESTO • GROWTH ADVISORY • OWN WHAT YOU MAKE • ", spin=True, mono_size=86)}</div>
<div><p class="kick rv" style="color:#D4AF37">Why listen to me</p><h2 class="rv">From A Pringles Can To <span class="gi">15 Books</span></h2>
<p class="rv">There's no shortage of people selling music business advice. Before you take mine, you should know one thing: I've done the work I'm teaching.</p>
<ul class="rv">{li}</ul>
<p class="rv">A Breakthrough Session with me is $500. This book is {price}.</p>
<div class="cmp rv"><div><small>One session</small><span class="a">$500</span></div><div><small>This book</small><span class="b">{price}</span></div></div>
<p class="rv">Same thinking. Same standards. You're just getting it on paper instead of on a call.</p>
<div class="rv"><a class="btn" href="{href}">{E(label)}</a><div class="pl">{E(line)}</div></div></div>
</div></section>"""


def question(b, price):
    return f"""<section class="light"><div class="n">
<p class="kick rv">The obvious question</p><h2 class="rv">"If A Session Is $500, Why Is This Book {price}?"</h2>
<p class="rv">Fair question. Here's the honest answer.</p>
<p class="rv">The book gives you the steps. A session is for when you want me looking at your business with you. Most people should start with the book.</p>
<p class="rv">And I'll be straight with you about the other reason. When this starts working for you, some of you will want to go further with me. That's how I win. Not by squeezing you on a book, but by earning your trust first.</p>
</div></section>"""


def reviews():
    cards = "".join(f'<div class="rev rv"><div class="st">★★★★★</div><p>“{E(q)}”</p><small>{E(n)}<i>{E(c)}</i></small></div>' for q, n, c in REVIEWS)
    return f"""<section class="light2"><div class="w">
<div class="center"><p class="kick rv">From readers</p><h2 class="rv">Don't Take My Word For It. <span class="gi" style="font-style:italic">Take Theirs.</span></h2></div>
<div class="revs">{cards}</div></div></section>"""


def risk(href, label, line):
    return f"""<section class="darks"><div class="n center">
<p class="kick rv" style="color:#D4AF37">✦</p><h2 class="rv">The Only Real Risk Is Staying Where You Are</h2>
<p class="rv">Read the page. If it doesn't show you one thing to fix, close it. If it does, order the book, read it cover to cover and use it.</p>
<p class="rv">The real cost on this page is closing it and keeping the same results another year.</p>
{cta(label, href, line)}</div></section>"""


def top_bar(b):
    return f'<div class="top">Music Biz Manifesto <i>· {E(b["title"])}</i></div>'


def hero(b, href, label, line, buy_h, buy_p):
    return f"""<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Music business growth advisory · Terrance Wilburn</p>
<h1 class="rv">{h1(b['h1'])}</h1>
<p class="sub rv" data-d="1">{E(b['sub'])}.</p>
{video(b)}
<div class="buy rv" data-d="2"><div><img src="{b['cover']}" alt="{E(b['title'])} by Terrance Wilburn"></div>
<div><h2>{E(buy_h)}</h2><p>{buy_p}</p><a class="btn" href="{href}">{E(label)}<small>{E(line)}</small></a></div></div>
<p class="proof rv"><span class="stars">★★★★★</span>From the author of <b>15 books</b>, six of them on the music business. Read by artists, producers and music companies that are already moving.</p>
<p class="pos rv">{b['pos']}</p>
</div></section>"""


def form_css(row):
    r = "#" + row
    return f"""
{r}{{background:#FBF8F1!important;padding:6px 20px 56px!important}}
{r} > div{{max-width:620px!important;margin:0 auto!important}}
{r} input,{r} select{{box-sizing:border-box!important;border:1px solid #DCCFB2!important;border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-size:16px!important;background:#fff!important;color:#221D12!important}}
{r} input:focus,{r} select:focus{{outline:none!important;border-color:#B8923D!important;box-shadow:0 0 0 3px rgba(212,175,55,.2)!important}}
{r} label,{r} span,{r} div,{r} p{{font-family:Montserrat,Arial,sans-serif}}
{r} button[type=submit],{r} button{{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;color:#231A03!important;border:0!important;border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.12em!important;text-transform:uppercase!important;box-shadow:0 14px 34px rgba(212,175,55,.22)!important}}
{r} button *{{color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important}}
{r} [id^="agreement-"]{{display:block!important;max-height:150px!important;overflow:auto!important;border:1px solid #E7DCC4!important;background:#fff!important;padding:12px 14px!important;border-radius:4px!important}}
{r} [id^="agreement-"] *{{font-size:12px!important;line-height:1.5!important;color:#5C5646!important}}
{r} [id^="orderbump-"]{{border-radius:6px!important;box-shadow:0 12px 30px rgba(60,40,10,.08)!important}}
"""


def paperback_top(key, row="__FORMROW__"):
    b = BOOKS[key]
    href, label = "#mbf-order", "Yes! I want the book"
    parts = [FONT_LINK, f"<style>{CSS}{form_css(row)}</style>", '<div class="mbb">', top_bar(b),
             hero(b, href, label, PRICE_LINE, "Get Your Copy Today...",
                  f'Tell me where to send it, and <b style="color:#F7F1E2">{E(b["title"])}</b> will be on its way to your door. A real {b["size"]} paperback.'),
             letter(b), inside(b, href, "Send me my copy", PRICE_LINE), discover(b, href, "Yes! I want these secrets", PRICE_LINE),
             fit(b, href, label, PRICE_LINE), why(b, href, "Send me the book", PRICE_LINE, PB_PRICE), question(b, PB_PRICE), reviews(),
             risk(href, "Yes! Send me a copy today", PRICE_LINE),
             f"""<section class="order" id="mbf-order"><div class="n"><p class="kick">Here is what to do next</p>
<h2>Where Should I Send Your Copy?</h2>
<p>Enter your name and shipping address below. $29.95 plus $9.99 U.S. shipping and handling. You get a confirmation email the moment you order.</p>
<div class="secure"><span class="lock"><svg width="16" height="18" viewBox="0 0 16 18" aria-hidden="true"><rect x="1" y="8" width="14" height="9" rx="2" fill="#231A03"/><path d="M4 8V5.5a4 4 0 0 1 8 0V8" fill="none" stroke="#231A03" stroke-width="2"/></svg></span><div><b>YOUR PAYMENT IS SECURE</b><span>SSL-encrypted checkout. Your card details go straight to Stripe and are never stored on this site.</span></div></div>
</div></section>""", "</div>", JS]
    return "".join(parts)


def paperback_after(key):
    b = BOOKS[key]
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a.format(size=b['size'], title=b['title']))}</p></details>" for q, a in FAQ_PB)
    return f"""{FONT_LINK}<style>{CSS}</style><div class="mbb">
<section class="light" style="padding-top:50px"><div class="w center">
<p class="kick rv">Questions</p><h2 class="rv">Everything Else You Might Be Wondering</h2>
<div class="faq rv">{faq}</div></div></section>
<section class="darks final"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Here is what to do next</p>
<h2 class="rv">You're One Decision Away From <span class="gi">Fixing Your {E(b['area'].title())}</span></h2>
<p class="rv">Fill out the short form above. Your copy of {E(b['title'])} ships to your door, and what I learned the slow way becomes yours to keep.</p>
<ul class="rv"><li>{E(b['title'])}, a real {b['size']} paperback</li><li>Plain steps you can use this week</li><li>Optional e-book and audiobook for $40</li></ul>
{cta("Yes! Send me a copy today")}
<div class="pps rv"><p><b>P.S.</b> {E(b['ps'])} <a href="#mbf-order" style="color:#D4AF37;text-decoration:underline">Get your copy here.</a></p>
<p><b>P.P.S.</b> {E(b['pps'])} <a href="#mbf-order" style="color:#D4AF37;text-decoration:underline">Order the book now.</a></p></div>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


def popup(key):
    b = BOOKS[key]
    return f"""{FONT_LINK}<style>{CSS}
.mbb.pop{{background:var(--dark);padding:34px 28px;text-align:center;border:1px solid rgba(212,175,55,.4);border-radius:8px}}
.mbb.pop h2{{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:30px;line-height:1.15;color:var(--cream);margin:0 0 12px}}
.mbb.pop p{{color:#CFC5AB;font-size:15.5px;max-width:460px;margin:0 auto 18px}}</style>
<div class="mbb pop"><p class="kick" style="color:#D4AF37">Before you go</p><h2>{E(b['popup_h'])}</h2><p>{E(b['popup_p'])}</p>
<a class="btn" href="{SITE}{b['guide_path']}">Send me the {E(b['guide'])}</a></div>"""


def ebook_page(key):
    b = BOOKS[key]
    href = SITE + b["eb_checkout"]
    line = "Digital edition · $19.99 · instant access"
    label = "Get the digital edition — $19.99"
    paper = f'<p class="pl" style="margin-top:14px">Want paper? <a href="{SITE}{b["pb_path"]}" style="color:#D4AF37;text-decoration:underline">Get the paperback for $29.95 + $9.99 U.S. S&amp;H</a></p>'
    parts = [FONT_LINK, f"<style>{CSS}</style>", '<div class="mbb">', top_bar(b),
             hero(b, href, label, line, "Read It Tonight...",
                  f'Get <b style="color:#F7F1E2">{E(b["title"])}</b> as a digital edition and start reading in minutes.' + paper),
             letter(b), inside(b, href, "Get the digital edition", line), discover(b, href, "Yes! I want these secrets", line),
             fit(b, href, "I'm ready. Get the digital edition", line), why(b, href, "Get the digital edition", line, EB_PRICE),
             question(b, EB_PRICE), reviews(), risk(href, "Yes! Get the digital edition", line),
             f"""<section class="darks final"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Here is what to do next</p>
<h2 class="rv">Start Reading <span class="gi">Tonight</span></h2>
<p class="rv">Tap the button, check out, and {E(b['title'])} is in your hands in minutes.</p>
{cta(label, href, line)}{paper}
<div class="pps rv"><p><b>P.S.</b> {E(b['ps'].replace('for $29.95 plus shipping', 'for $19.99 as a digital edition'))} <a href="{href}" style="color:#D4AF37;text-decoration:underline">Get it here.</a></p>
<p><b>P.P.S.</b> {E(b['pps'])} <a href="{href}" style="color:#D4AF37;text-decoration:underline">Start reading now.</a></p></div>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>""",
             "</div>", exit_box(key), JS]
    return "".join(parts)


def exit_box(key):
    """The 'Before you go' box for e-book pages. Same job as the old exit box:
    shows once when the mouse leaves the top of the window (desktop only)."""
    b = BOOKS[key]
    return f"""<style>
#mbx2{{position:fixed;inset:0;z-index:99999;display:none;align-items:center;justify-content:center;padding:16px}}
#mbx2.on{{display:flex}}
#mbx2 .bg{{position:absolute;inset:0;background:rgba(5,5,5,.78)}}
#mbx2 .card{{position:relative;width:100%;max-width:520px;animation:mbx2In .35s ease-out}}
#mbx2 .x{{position:absolute;top:10px;right:10px;z-index:3;width:34px;height:34px;border:0;border-radius:50%;background:rgba(255,255,255,.14);color:#fff;font:400 24px/34px Arial,sans-serif;cursor:pointer;padding:0}}
#mbx2 .pop{{background:#0B0B0B;padding:34px 28px;text-align:center;border:1px solid rgba(212,175,55,.4);border-radius:8px}}
#mbx2 .pop h2{{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:30px;line-height:1.15;color:#F7F1E2;margin:0 0 12px}}
#mbx2 .pop p{{color:#CFC5AB;font-size:15.5px;max-width:460px;margin:0 auto 18px;font-family:Montserrat,sans-serif}}
@keyframes mbx2In{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
</style>
<div id="mbx2" role="dialog" aria-modal="true" aria-label="Before you go"><div class="bg"></div><div class="card mbb">
<button class="x" type="button" aria-label="Close">×</button>
<div class="pop"><p class="kick" style="color:#D4AF37">Before you go</p><h2>{E(b['popup_h'])}</h2><p>{E(b['popup_p'])}</p>
<a class="btn" href="{SITE}{b['guide_path']}">Send me the {E(b['guide'])}</a></div></div></div>
<script>(function(){{var k='mbx2_{key}',box=document.getElementById('mbx2');if(!box)return;
function seen(){{try{{return localStorage.getItem(k)==='1'}}catch(e){{return false}}}}
function mark(){{try{{localStorage.setItem(k,'1')}}catch(e){{}}}}
function close(){{box.classList.remove('on')}}
box.querySelector('.x').onclick=close;box.querySelector('.bg').onclick=close;
document.addEventListener('keydown',function(e){{if(e.key==='Escape')close()}});
setTimeout(function(){{document.addEventListener('mouseout',function h(e){{if(e.relatedTarget||e.clientY>0||seen())return;
mark();box.classList.add('on');document.removeEventListener('mouseout',h)}})}},2500);}})();</script>"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "books")
    os.makedirs(out, exist_ok=True)
    import re
    bad = re.compile(r"\b(free|independent|indie|workshop|training|subscribe)\b", re.I)
    for k in BOOKS:
        for name, fn in (("pb-top", paperback_top), ("pb-after", paperback_after), ("popup", popup), ("ebook", ebook_page)):
            h = fn(k)
            open(os.path.join(out, f"{k}-{name}.html"), "w").write(h)
            txt = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)
            txt = re.sub(r"<[^>]+>", " ", txt)
            hits = bad.findall(html.unescape(txt))
            if hits:
                print("WORDS", k, name, hits)
        print(k, "ok")
