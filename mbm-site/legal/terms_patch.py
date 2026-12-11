# Dec 11, 2026: Music Biz Manifesto is now a music business growth advisory and strategy firm.
# Adds: advisory positioning, educational/strategic-framework disclaimer (not legal/tax/financial advice,
# no guaranteed outcome), IP ownership by VIRGO 81 LLC, B2B purchase terms (cards, invoices, POs,
# single-seat vs team license), paid newsletters, group coaching.
# Each entry is (old, new). Every old string must appear exactly once in the page's Raw HTML.
import json

TERMS = [
 ("<p><b>VIRGO 81 LLC.</b></p>",
  "<p><b>VIRGO 81 LLC.</b></p><p><b>Last updated: December 11, 2026</b></p>"),
 ("any product, service, coaching program, masterclass, consultation, membership, digital download, book, audiobook, music, video, audio recording, template, worksheet, or other material",
  "any product, service, advisory or strategy session, coaching program, group coaching, high-ticket self-paced course, masterclass, consultation, membership, paid newsletter, digital download, book, audiobook, music, video, audio recording, template, SOP (standard operating procedure), worksheet, or other material"),
 ("you agree to the following terms.</p>",
  "you agree to the following terms.</p>"
  "<h3>ABOUT MUSIC BIZ MANIFESTO</h3><p>Music Biz Manifesto is a music business growth advisory and strategy firm, and a brand owned and operated by VIRGO 81 LLC. We advise artists, producers and music businesses on marketing, compliance and sustainability. We do this through group coaching, high-ticket self-paced courses, templates and SOPs, paid newsletters, books and other digital products (together, \"Products\"). In these Terms, \"we,\" \"us\" and \"our\" mean VIRGO 81 LLC. and its Music Biz Manifesto brand.</p>"),
 ("<h3>ALL SALES ARE FINAL</h3>",
  "<h3>BUSINESS PURCHASES, INVOICES AND LICENSES</h3>"
  "<p><b>Buying for a business.</b> If you buy for a company or other organization, you agree to these Terms for that business and confirm you have the authority to do so. In that case, \"you\" means both you and the business.</p>"
  "<p><b>How businesses pay.</b> Businesses may pay by company credit or debit card at checkout. If we agree in writing to bill your business by invoice or purchase order, the invoice states the Product, the price, the license type, the number of seats, the due date and how to pay: ACH bank transfer, wire transfer or company check. Access begins when payment clears. The PAYMENTS OVER $2,000 rules above still apply.</p>"
  "<p><b>Purchase orders.</b> Terms printed on or attached to your purchase order, vendor form or procurement portal do not change these Terms, unless we sign a written agreement that says otherwise.</p>"
  "<p><b>Single-seat license (the standard).</b> Every purchase is a single-seat license unless the checkout page, invoice or a signed agreement says \"Team License.\" A single-seat license is for one named person. Logins, files and recordings may not be shared with anyone else, including co-workers, clients or team members.</p>"
  "<p><b>Team License.</b> A Team License is a single-company license. It covers only the number of named seats shown on the checkout page, invoice or signed agreement, for people who work inside the buying business. Each seat is for one named person. To add people, buy more seats. Prices for added seats are shown at checkout or on your invoice. A Team License does not allow use with or for outside clients, resale, or teaching anyone outside your business.</p>"
  "<p><b>Internal use only.</b> Under any license, Products are for use inside your own business. You may not resell them, rebrand them, deliver them to your clients, or use them to build a competing product, course, template or service.</p>"
  "<p><b>Taxes.</b> Prices do not include sales, use or similar taxes unless the checkout page says so. You pay any such taxes that apply to your purchase.</p>"
  "<h3>PAID NEWSLETTERS</h3><p>A paid newsletter is a subscription. It renews and is charged at the price and on the schedule shown at checkout until you cancel. You may cancel at any time by emailing info@musicbizmanifesto.com from the email address on the subscription. The cancellation takes effect at the end of the period you already paid for. Past charges and partial periods are not refunded. Each subscription is a single-seat license, so issues may not be forwarded, posted or shared outside that license.</p>"
  "<h3>GROUP COACHING</h3><p>A seat in a group coaching session is for one named person, unless a Team License says otherwise. Sessions are group sessions unless your order clearly says one-on-one. We may change the date or time of a live session. If we do, your seat moves to the new date or time. Missed sessions are not refunded. You may not record live sessions, or share their recordings, links or materials.</p>"
  "<h3>ALL SALES ARE FINAL</h3>"),
 ("<h3>EDUCATIONAL PURPOSES ONLY</h3><p>All information provided by VIRGO 81 LLC. is intended solely for educational, informational, personal development, and business coaching purposes.",
  "<h3>EDUCATIONAL AND STRATEGIC FRAMEWORKS, NOT ADVICE</h3><p>All information provided by VIRGO 81 LLC. is intended solely for educational, informational, personal development, and business coaching purposes. Our Products, including our courses, templates, SOPs, newsletters, coaching and advisory sessions, give you educational and strategic frameworks and operational models. They do not promise any financial outcome. Not reaching a revenue goal or any other result is not grounds for a refund, credit or chargeback. They are not legal advice, tax advice, accounting advice or investment advice, including anything we teach about contracts, copyrights, royalties, business entities, compliance or taxes. Using our Products does not create an attorney-client, accountant-client, fiduciary or employment relationship. Before you act on anything that affects your legal rights, contracts, taxes or money, talk with a licensed professional where you live."),
 ("coaching materials, frameworks, templates, worksheets, presentations, graphics, trademarks, logos, branding, systems, methodologies, and downloadable resources, are the exclusive property of VIRGO 81 LLC. and are protected by applicable intellectual property laws.</p>",
  "coaching materials, frameworks, PDFs, templates, SOPs, worksheets, paid newsletters, coaching recordings, presentations, graphics, trademarks, logos, branding, systems, methodologies, and downloadable resources, are the exclusive property of VIRGO 81 LLC. and are protected by applicable intellectual property laws. VIRGO 81 LLC. owns all copyrights, trademarks (registered or not), trade names and other intellectual property rights in the Music Biz Manifesto name and logo and in every Product. Buying a Product gives you a license to use it under these Terms. It does not transfer ownership of anything.</p>"),
 ("Purchases grant a limited, non-transferable, revocable license for personal use by the purchaser only.",
  "Purchases grant a limited, non-exclusive, non-transferable, revocable license for use by the purchaser only, under the single-seat or Team License terms above. You may not resell, share, give away, post in groups or communities, upload to file-sharing sites, or load our materials into AI tools to train them or to build other products. If you share, resell or copy our materials without written permission, we may end your access without a refund and use every legal remedy available, including claims for damages and court orders to stop the use."),
]

PRIVACY = [
 ("<p class=\"updated\">Last updated: November 11, 2026</p>",
  "<p class=\"updated\">Last updated: December 11, 2026</p>"),
 ("collects and uses information through Music Biz Manifesto.</p>",
  "collects and uses information through Music Biz Manifesto, its music business growth advisory and strategy brand.</p>"),
 ("Payment information is processed by providers such as Stripe.</p>",
  "Payment information is processed by providers such as Stripe. When a business buys from us, we may also collect the company name, billing contact, billing address, invoice and purchase order details, tax details, and the names and emails of the people who hold its license seats.</p>"),
 ("<p>To deliver products and services, process orders, schedule coaching,",
  "<p>To deliver products and services, manage licenses and seats, process orders and invoices, deliver paid newsletters, schedule coaching,"),
]

if __name__ == "__main__":
    json.dump({"terms": TERMS, "privacy": PRIVACY}, open(__file__.replace("terms_patch.py", "legal_patch.json"), "w"), indent=1)
    print("ok", len(TERMS), len(PRIVACY))
