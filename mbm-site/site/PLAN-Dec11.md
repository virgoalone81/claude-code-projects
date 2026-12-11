# MBM whole-site rebuild: plan and state (Dec 11, 2026, 3:30 PM ET)

His order (3:14 PM): "ALL PAGES IN MBM MUST HAVE NEW on BRAND UPDATE with transitions. Book pages should resemble this style https://www.trashmantocashman.com/get3. Delete redirect pages found in radio ready funnel. And update all funnel names tocs is not the one listed. Update all guide pages (EVERY PAGE ON MBM needs this new update, link and email check.)"

## Inventory (systeme, musicbizmanifesto.com only; VIRGO 81 funnels untouched)
- 23 MBM funnels, 186 steps: 25 opt-in (squeeze), 34 checkouts (offer-form), 19 sales pages, 14 upsells, 13 downsells, 34 order thank-you, 10 opt-in thank-you, 31 info pages (15 are "Old link forward" / "Store link" redirects), 3 webinar, 3 legal (terms, privacy, session policy).
- Full inventory saved in his Chrome: localStorage key __mbm_inv_2026_12_11 on systeme.io (sid, fid, type, pageId, path, element counts, raw HTML size, redirect flag).
- Internal API: funnel steps list GET /api/dashboard/customer/funnels/<fid>/steps/list; step detail GET /api/dashboard/customer/funnels/steps/<sid> (page.path); page GET /dashboard/editor/api/page/<pid>/edit, save POST /dashboard/editor/api/page/<pid>/save/v2 {content: JSON string, locale}; campaign step GET/PUT /api/dashboard/customer/mailing/campaigns/steps/<id>.
- Work through his own Chrome (Claude in Chrome, signed in to systeme). Never run a script that changes page text before the page's own code finishes drawing (React hydration error blanks sections).

## Radio Ready redirect pages (3): /mag (Magazine Redirect, page 45294360), /free (Free Ads Redirect, 45844215), /card (Postcard Redirect, 45843899)
- All three forward to /radio-ready-paperback with tracking tags.
- Link-Check-Dec11 found /card (postcards), /mag (magazine ads) and /free printed in his Amalgamate books and MBM PDFs. Deleting them breaks those printed addresses. Asked him before deleting.

## "tocs is not the one listed"
- In the 6 book funnels the upsell steps are named <book>-tocs and the downsells <book>-tocs-pdf, but since Dec 3 they sell the Get Heard and Paid minicourse ($247) and the 30-Day Planner ($19.99), not The Overworked Creator System. Rename the steps (and funnel names) to match what they sell.

## Book page style (from trashmantocashman.com/get3, studied in his Chrome)
- Dark warm black hero; serif display headline (Fraunces 650) with gold italic phrases; cream body text; Montserrat body.
- Video with gold "make sure your sound is on" pill; order box: book cover + "Get your copy today" + gold gradient button with the price line inside/under it.
- Proof line with stars; positioning paragraph.
- Cream section: "A letter from <author>" long letter, pull quotes with gold left rule, signature.
- "Inside the book": cover left, three pillars right, gold button + price line.
- "What you will discover": two-column white cards with gold check circles (fascinations).
- "This book is not for everyone": IS for you / NOT for you cards.
- "Why listen to me": author proof list.
- "The obvious question": why this price.
- Reviews grid, guarantee ("You risk nothing but staying where you are"), FAQ accordion, final CTA with recap, P.S. and P.P.S., small footer.
- MBM version: MBM black and brushed gold, his real covers and his real proof only, no invented reviews or numbers, no "free", no "independent", winners language, prices as they are now.

## Order of work
1. Funnel and step names. 2. Radio Ready redirects (after his answer). 3. Book sales pages (6) in the reference style. 4. Paperback and e-book checkouts, upsells, downsells, thank-you pages (brand skin + copy). 5. Guide opt-in pages (14) and their thank-you pages. 6. Everything else (HOT BEATS, 30-Day Artist, Make More Songs, minicourse, textbook, Breakthrough, quiz, scorecard, partners, case study, studio session, 3 Secrets, TOCS, masterclass, legal). 7. Link check on every page + email check on every opt-in.
