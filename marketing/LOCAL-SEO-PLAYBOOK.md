# Local SEO playbook — Luxe Beauty Yanchep

Companion to `GOOGLE-BUSINESS-PROFILE.md`. That file is the one-time setup;
this is the ongoing work and the reasoning behind the on-site suburb pages.

---

## 1. The honest hierarchy

For "lash extensions near me" in the northern corridor, ranking works like this:

| Lever | Impact | Status |
|---|---|---|
| **Google Business Profile + reviews** | Owns the map pack, which sits above every organic result | Profile is LIVE (138 views in Oct 2026). **Zero reviews** and the category shows "Beauty salon", not "Eyelash salon" — see section 0 |
| Homepage + lash prices + eyebrows pages | The three pages that can rank for Yanchep searches | Done (2026-11-09 pass) |
| Suburb landing pages | Wins organic for "lash extensions <suburb>" | 10 pages + hub since 2026-12-29 (was 22). See section 0 |
| Guides | Questions people ask before they pick a salon | 6 guides + hub |
| Citations (NAP consistency) | Supporting trust signal | Not started |
| Backlinks | Slow, compounding. The reason Google is not crawling the site | Not started |

**The suburb pages cannot rank you in the map pack.** Map-pack position is
proximity + category + review signals, and nothing on the website changes it.
If only one thing gets done this month, it is the profile and ten reviews.

---

## 0. Where things stand

### 2026-12-29 pass

**Measured first (Search Console, 28 days to 26 Dec):**

- **29 of 41 pages indexed** (6 on 9 Nov, 27 on 24 Dec). Not indexed: Two Rocks, Clarkson, Merriwa,
  Quinns Rocks, Ridgewood, Banksia Grove, Carramar, Burns Beach, Joondalup, Tapping, the contact page
  (all never crawled) and the Perth cost guide (crawled, not indexed). Google was crawling the suburb
  pages in no sensible order: seven outer-ring pages were indexed while Two Rocks was not.
- Homepage: 223 impressions, 10 clicks, average position 8.2. "eyebrows yanchep" position 7.1,
  "yanchep beauty" 5.8, "yanchep beauty salon" 10, "lashes butler" 9.7 (7 impressions, no clicks).
- Guides: swimming 213 impressions (position 26), classic vs hybrid vs volume 194 (position 56),
  guides hub 128 (position 56). One click between them. The words people typed: "classic vs volume
  lashes", "hybrid vs classic lashes", "classic and volume lash mix", "can you swim with eyelash
  extensions", "chlorine and lash extensions", "volume vs mega volume lashes".
- The seven indexed outer-ring suburb pages earned 8 impressions and no clicks between them.
- Some Indonesian queries ("jasa eyelash extension") show at position 40 to 75. Ignore them.
- Google listing (read only): primary category is now **Eyelash salon**, hours match Square,
  **still zero reviews**.
- ChatGPT and Claude named Luxe in 0 of 4 local questions each (report 2026-12-24). Two of those four
  questions asked about lash lifts and brow lamination, which are not on the menu. Fixed (below).
- The old lash lift and brow lamination pages are not a problem: all four are noindex pages that
  forward to the services page and are not in the sitemap. The eyebrows page says plainly that
  lamination, henna and microblading are not offered.

**Changed:**

1. **Suburb pages cut from 22 to 10 and rewritten.** Kept: Eglinton, Two Rocks, Alkimos, Jindalee,
   Butler, Merriwa, Quinns Rocks, Ridgewood, Clarkson, Mindarie (all within about 20 minutes).
   Folded into the hub: Banksia Grove, Carramar, Kinross, Currambine, Joondalup, Burns Beach, Iluka,
   Connolly, Ocean Reef, Mullaloo, Tapping, Wanneroo. Each old address is now a noindex page that
   forwards to `areas-we-serve.html` straight away (GitHub Pages cannot send a real redirect; this is
   the same method as the old lash lift pages). This closes the "outer ring" decision below.
2. **The old suburb copy made claims nobody had checked.** "A large share of the regular client list
   lives there", "almost every Wanneroo client came from another Wanneroo client", "the closest lash
   salon to Two Rocks", and one page said the gallery shows "real client sets rather than stock
   imagery" (the photos are stock). All gone. The new pages say what can be checked: road distance
   and drive time (open map routing, suburb centre to central Yanchep), the route, the train
   stations, the opening hours, and who the studio suits. The distances on the old pages were
   straight-line and the drive times were optimistic (Butler was "13 minutes", it is about 16).
   `check.py` now fails the build if those wordings come back, or if a folded page is revived.
3. Suburb titles and descriptions rewritten for clicks, e.g. "Lash Extensions Butler | Private
   Studio 16 Min Away". The heading says "near Butler", not "in Butler".
4. **Guides.** A "Short answer" box now sits at the top of the three guides people find, plus the
   cost guide. Classic vs hybrid vs volume: new title, a head-to-head section using the exact
   comparisons people search, four more questions. Swimming: new title (ocean, pool, chlorine), an
   at-a-glance table, four more questions. How long they last: one more question.
5. **Homepage.** New "At a glance" block in plain text: what, where, hours, prices, phone, nearest
   suburbs. The footer phone and email are filled in by script, which AI crawlers do not run, so until
   now the only readable phone number was in the hidden data. New question "Is Luxe Beauty Yanchep a
   beauty salon?" for the "yanchep beauty salon" searches. Description now leads with "eyelash
   extensions". The contact page shows the phone and email as plain text.
6. `llms.txt`: nearest suburbs with road distances, what is not offered, a Two Rocks / Eglinton /
   Alkimos answer, opening hours as a question.
7. Parking wording: the contact page says "free street parking directly outside" and other pages
   said "free off-street parking". The generated pages now just say "free parking".
   **Ask Bec which is right** and fix the contact page if needed.
8. Off the site: the AI visibility questions now ask about infills and eyebrows instead of lash
   lifts and lamination (`~/JesseOS/workspace/ai-visibility/ai_visibility.py`). Four new weekly
   Google posts added to the rotation, 14 in all (`~/JesseOS/workspace/gbp/luxe_post.py`).

9. **IndexNow was not reaching Bing.** Bing answered "403, unauthorized to access the site" to the
   key made on 9 Nov, even though the key file was live and correct (Yandex accepted the same ping).
   That fits "Bing has indexed nothing". A new key was issued and Bing accepted all 29 pages (HTTP
   202) on 2026-12-29. `indexnow.py` now pings each engine separately and prints each answer. The
   sure fix is still Bing Webmaster Tools (section 5, with Bing Places).

**Not changed on purpose:** the homepage title (it ranks), prices, services, photos, the listing.
No new guides: Search Console shows no demand that the existing ones do not cover.

**Measure next:**

- **8 Jan 2027** (weekly report): the sitemap now has 29 pages. Expect "indexed" to drop from 29 to
  about 22 as the folded pages leave, then climb. Two Rocks, Clarkson, Merriwa, Quinns Rocks,
  Ridgewood and contact should be crawled by then. If Two Rocks is still not crawled, inspect it by
  hand in Search Console and press Request indexing.
- **26 Jan 2027** (four weeks): position of "classic vs volume lashes", "hybrid vs classic lashes"
  and "can you swim with eyelash extensions" (were 58, 64, 68). Clicks on the Butler page (was 0 from
  54 impressions). Homepage clicks (was 10 in 28 days).
- **Do not edit these pages again before 26 Jan.** Every edit restarts the clock.
- AI visibility report each week: 0 of 4 today. It will not move until there are reviews and
  listings on other sites (section 5).

### Measured 2026-11-09

Numbers from Search Console (`GSC_SITE=sc-domain:luxebeautyyanchep.com python3 ~/JesseOS/workspace/gsc/gsc.py ...`):

- **About 80 impressions and 2-4 clicks a week**, average position 7. Yanchep is a small market.
- **Only 6 of 32 pages were indexed** seven weeks after launch. 26 had never been crawled, including
  every suburb page bar none and both guides. Google knows the URLs exist and has not bothered to
  fetch them. That is a trust problem (new domain, no links, no reviews), not a content problem,
  and more pages do not fix it.
- The searches the site actually shows for: "eyebrows yanchep" (position 6, the most-seen query),
  "yanchep beauty", "yanchep beauty salon", "lash extensions near me". Nothing suburb-specific.
- **Bing has indexed nothing.** Bing feeds ChatGPT search, Copilot and DuckDuckGo.
- Mobile Lighthouse on the homepage before this pass: performance 82, largest paint 4.0s.

What was done about it on 2026-11-09:

1. Homepage: the `<h1>` is now "Lash extensions & brows · Yanchep, WA" (the brand line keeps its
   look as a styled paragraph). Added a price list, an eyebrows section, nine FAQs, guide links and
   links to the six nearest suburbs. Title tag untouched.
2. New `eyebrows-yanchep.html`, for the query the site is already seen for.
3. Four new guides (how long lashes last, swimming, first appointment, weddings) plus a guides hub.
4. Aftercare page rebuilt into a proper guide with FAQs. Services, about, contact and gallery got
   real titles and structured data.
5. Speed: fonts are self-hosted, every photo is WebP with phone-sized versions.
6. Sitemap priorities now favour the pages that can win: Yanchep pages first, the five nearest
   suburbs next, the outer ring last. `lastmod` only moves when a page really changes.
7. IndexNow set up for Bing (`marketing/seo/indexnow.py`).
8. The Google Maps listing is linked from the site's structured data, the contact page and aftercare.

Second pass, same day:

9. `lash-infills-yanchep.html`. Australians search "lash infills"; the word was nowhere on the site
   (the menu says refills). The page also speaks to people whose lash technician has moved on.
10. Two more guides: do extensions damage natural lashes, and lash styles by eye shape. 41 pages in all.
11. **Review link: `luxebeautyyanchep.com/review`** forwards to the Google review form. Printable
    cards are in `marketing/review-card/` (`review-cards-a4.pdf`, four to a page; `review-card.png`
    for sending). The QR code points at the short link, so if Google's link ever changes, edit
    `review.html` and the printed cards keep working.
12. Weekly index report: `com.jesse.gsc-weekly-luxe` (Thursdays 07:10) writes
    `~/JesseOS/workspace/gsc/reports/luxe-<date>.md` and sends the count to Jesse's phone.
    Baseline 2026-11-09: 6 of 41 indexed.
13. Fixed the homepage ticker (items after the third were invisible).

**Decided 2026-12-29 (see the top of this section): folded into the hub.** The original note:
the outer-ring suburb pages. Kinross, Currambine, Joondalup, Burns Beach,
Iluka, Connolly, Ocean Reef, Mullaloo, Tapping and Wanneroo are 23-30 minutes away with their own
lash salons. They were left in place because Google has not judged them yet. If Search Console still
shows them as "Discovered - currently not indexed" in mid-January 2027, fold them into the hub page
and keep only the pages earning impressions.

**What moves the needle from here is off the website:** Google reviews, the profile's primary
category, real client photos, and a handful of genuine links. See sections 3 and 5.

---

## 2. What was built on-site, and why it is shaped this way

> **Out of date since 2026-12-29:** there are now 10 suburb pages, not 22, and the copy rules are at
> the top of `marketing/seo/suburbs.py`. The rest of this section is kept as history.

**22 individual suburb pages** (`lash-extensions-<suburb>.html`) covering the genuine
catchment out to ~30 minutes:

*Inner (≤25 min):* Eglinton · Two Rocks · Alkimos · Jindalee · Butler · Merriwa ·
Quinns Rocks · Ridgewood · Clarkson · Mindarie · Banksia Grove · Carramar
*Outer (20–30 min):* Kinross · Currambine · Joondalup · Burns Beach · Iluka ·
Connolly · Ocean Reef · Mullaloo · Tapping · Wanneroo

**One hub page** (`areas-we-serve.html`) — 22 linked suburb cards plus 39 wider-ring
rows, covering all **62 suburbs** inside 40 km with real distances and drive times.

**4 guide pages** — the higher-volume play. These target what people search *before*
they look for a salon, and carry no doorway risk because they are not geo-targeted:

| Page | Targets |
|---|---|
| `lash-extensions-cost-perth.html` | "how much do lash extensions cost perth" |
| `classic-vs-hybrid-vs-volume-lashes.html` | "classic vs hybrid vs volume" |

**Expect the guides to out-earn the suburb pages.** "How much do lash extensions cost"
has more monthly volume than every suburb query on this site combined. They also earn
links, which suburb pages never do.

### Why not a page per suburb for all 62

Because that is a doorway-page pattern, and Google's scaled-content-abuse policy targets
it directly. The risk is not that the extra pages fail to rank — it is that they drag the
**whole domain** down, including pages that already work. A new, low-authority domain is
exactly the profile that classifier is tuned for.

The tiering is the hedge: deep unique pages where there is genuine commercial intent, one
strong hub for the long tail.

### The uniqueness bar these pages must clear

Every page carries its own drive time, route, landmark, local angle and three
suburb-specific FAQs, at ~660 words each. Measured 8-gram overlap:

| Comparison | Max | Mean |
|---|---|---|
| suburb vs suburb | **0.336** | 0.276 |
| guide vs guide | 0.069 | 0.068 |
| suburb vs guide | 0.072 | 0.068 |

Above ~0.70 is doorway territory. Roughly half of every suburb page is text found
nowhere else on the site; the shared remainder is the pricing table, nav and footer,
which is legitimate.

> **If you add a suburb, write real copy for it.** Do not duplicate another suburb's
> block and swap the name — that is precisely what the tiering exists to avoid.
> Re-run the uniqueness check after any change and keep max overlap under 0.45.

### Rebuilding

```bash
marketing/seo/build_all.sh              # every generator in the right order, then the checks
python3 marketing/seo/indexnow.py       # after the change is LIVE: tells Bing what changed
GSC_SITE=sc-domain:luxebeautyyanchep.com python3 ~/JesseOS/workspace/gsc/gsc.py submit-sitemap
```

`build_all.sh` ends with `check.py`, which fails the build on a broken link, a missing image,
FAQ markup that does not match the page, a description over 160 characters, prices that disagree
with `prices.py`, or suburb pages that have drifted too close to each other.

Content lives in `suburbs.py`, `guides.py` + `guides_more.py`, `build_yanchep.py` (lash prices
page), `build_brows.py` (eyebrows page) and `build_schema.py` (homepage FAQ, structured data,
`llms.txt`). Nav and footer are in `build_seo.py` and are copied onto the hand-written pages
(index, services, about, aftercare, gallery, contact) by `build_schema.py`. `finalize.py` runs last:
WebP images, fonts, sitemap. To add a photo, drop the `.jpg` in `photos/` and rebuild.

### Technical

- Every page preloads its own hero image (`fetchpriority="high"`) — the hero is the LCP
  element sitewide, and it was previously unprioritised.
- 36 pages, 88 JSON-LD blocks, all parsing. Service + FAQPage + BreadcrumbList on suburb
  pages; Article + FAQPage + BreadcrumbList on guides; full 62-locality `areaServed` on
  the homepage `BeautySalon` node.

## 3. Review engine — the actual ranking lever

Review **count, recency and velocity** is the biggest movable factor in the map
pack. A new profile with 10 genuine reviews beats a five-year-old one with 2.

**The workflow that works:**
1. Ask **at the appointment**, while she is there and happy — not by text later.
2. Send the short review link the same evening.
3. Reply to every review, including bad ones. Google weights owner responses.

**Target:** 10 in the first month, then 2–3 a week.

**Never** buy reviews, post them yourself, or offer a discount for one. Google
detects velocity anomalies, and review-gating breaches their policy. Suspensions
are very hard to reverse.

### The link and the card

- Link to text or say: **luxebeautyyanchep.com/review**
- Card to leave by the mirror or hand over: `marketing/review-card/review-cards-a4.pdf`
- Text for the same evening: "Hi [name], thanks for coming in today! If you're happy with your
  lashes, a quick Google review would mean a lot: luxebeautyyanchep.com/review"

Ask everyone, not only the clients you expect to be happy. Asking only happy clients is review
gating, which Google's rules forbid.

### Ask script (say it, don't send it)

> "If you're happy with these, would you mind leaving a quick Google review?
> It genuinely is the whole reason people find me. I'll text you the link tonight."

### Reply templates

**5★** — "Thank you so much, [name]! So glad you love them. See you at your refill."

**3★ or under** — "Thanks for the honest feedback, [name], and I'm sorry these
weren't what you hoped for. I'd like to put it right — could you message me so we
can sort it out?" *(Never argue. The reply is for the 200 people reading it, not
the reviewer.)*

---

## 4. Google Posts — 8 drafts, one a week

Post weekly from the profile. Posts signal an active business and show in the panel.

1. **Now booking the northern corridor** — "Lash extensions, refills and brow shaping from a private studio in Yanchep. Classic sets from $120, and I only ever book one client at a time." → Book
2. **Which set suits you** — "Not sure which you want? Classic is one extension per lash ($120), hybrid mixes in fans ($140), volume is all fans ($160). Send a photo of your natural lashes for an honest rec." → Book
3. **Brow shape & tint** — "Brows shaped to your face, not a stencil, and tinted for depth. Add it to any lash set or refill for $40, or $25 for the shape alone." → Book
4. **Refill reminder** — "Refills every 2–3 weeks keep a set going indefinitely. Classic refills are $60 at two weeks and $75 at three; hybrid, volume and mega volume refills are priced in proportion. Past four weeks it's usually a new full set — book before you leave." → Book
5. **Coming from further out** — "Clients travel from Butler, Clarkson, Mindarie and Joondalup. Add a brow shape and tint with a lash tint for $60 and make one trip do the work of two." → Learn more → /areas-we-serve.html
6. **Event lashes** — "Wedding or event coming up? Book 3–5 days before, not the morning of — it gives shedding time to settle and leaves room to adjust." → Book
7. **Patch tests** — "First time with tint or adhesive? A patch test 48 hours ahead is free and takes two minutes. Worth tying to another trip if you're driving in." → Book
8. **Lash health** — "If your natural lashes need a break, I'll tell you. Sometimes the right answer is a few weeks off — a set applied over damaged lashes helps nobody." → Book

---

## 5. Citations — NAP consistency

Same **name, area, phone** everywhere. Inconsistency is a live ranking drag.

**Canonical NAP:**
```
Luxe Beauty Yanchep
Yanchep WA 6035  (service-area business — do NOT publish the street address)
0411 487 177
https://luxebeautyyanchep.com
```

Status 2026-12-29: none of these could be done by Claude, because each one needs an account in
Bec's name or a code sent to her phone. Ranked by what they are worth, with steps:

1. **Google reviews** (still zero). Section 3. Nothing else on this list matters as much.
2. **Bing Webmaster Tools**: bing.com/webmasters, sign in with a Microsoft account, choose "Import
   from Google Search Console" and pick luxebeautyyanchep.com. Five minutes. It shows whether Bing
   has indexed anything, which nobody can see today. Do it in the same sitting as:
   **Bing Places**: bingplaces.com, sign in with a Microsoft account, choose "Import from Google
   Business Profile", sign in to the Google account that owns the listing, confirm. Ten minutes.
   Bing feeds ChatGPT search, Copilot and DuckDuckGo.
3. **Apple Business Connect**: businessconnect.apple.com, sign in with an Apple ID, add "Luxe Beauty
   Yanchep", choose "customers do not visit" / service area so the home address stays private,
   verify by the phone call to 0411 487 177.
4. **Instagram Name field** (see `YANCHEP-NUMBER-ONE.md` section 2): one minute in the app.
5. **Facebook Page**: the site already links to facebook.com/luxebeautyyanchep. Check it exists,
   has the same name, phone, hours and website, and the category "Eyelash service" or "Beauty salon".
6. **Free directories**, same name, "Yanchep WA 6035" (no street address), phone and website on each:
   Yellow Pages (yellowpages.com.au, "List your business"), True Local, Localsearch, Hotfrog, Yelp
   Australia, Word of Mouth (womo.com.au). Each takes five minutes and sends a code to email or phone.
   Decline every paid upgrade.
7. **Square**: in the Square dashboard, make sure the online booking site shows the website address.
8. Local: ask to be listed by the Yanchep Two Rocks community pages and any local business
   directory Bec already deals with. Never pay for a listing.

Original list:
- [ ] **Bing Places** — can import directly from Google Business Profile
- [ ] **Apple Business Connect** — Apple Maps; every iPhone "near me" search
- [ ] Facebook Page (category: Beauty Salon)
- [ ] Instagram business profile — link to the site, not Linktree
- [ ] True Local · Yellow Pages AU · Hotfrog AU · StartLocal
- [ ] Yanchep / Two Rocks community Facebook groups (participate, don't spam)
- [ ] Local school fete and sports club sponsorships — cheap, genuine local links

---

## 6. Measuring it

Set up once:
- [ ] **Google Search Console** — verify via DNS, submit `sitemap.xml`
- [ ] **GBP Insights** — track calls, direction requests, booking clicks monthly

**Leading indicator:** map-pack position for "lash extensions yanchep" and
"eyelash extensions butler". **Lagging indicator that actually matters:** bookings.

Check Search Console at 30 days for the suburb pages. Expect nothing for 4–8
weeks — new pages on a new domain take that long to settle.

### Watch for this

If impressions across the whole site drop sharply after the suburb pages index,
that is the scaled-content signal firing. The fix is to consolidate: cut the
weakest suburb pages into the hub and keep only those earning impressions.
Unlikely at 12 well-differentiated pages, but worth knowing the failure mode.

---

## Directory listings 2026-12-29

Claude worked through every directory below from the Mac mini with Bec's business email, in two passes
(the second after Jesse gave Bec's surname and said yes to signing in to her existing Microsoft account
by emailed code). **Nothing is publicly live yet.** Three are created and waiting on one thing each.
No street address was entered anywhere. The ABN is still unknown.

Details used everywhere: Luxe Beauty Yanchep · Yanchep WA 6035 (no street) · 0411 487 177 ·
https://luxebeautyyanchep.com · bec@luxebeautyyanchep.com · hours as on the contact page ·
category eyelash service / beauty. Owner name Bec Dolby only in account fields.

No existing Luxe or old Blush Beauty Parlour listing was found on Bing Maps, True Local, Hotfrog,
StartLocal, Cylex, Brownbook, Word of Mouth, Yelp, Local Business Guide or yancheptworocks.com.au
(Yellow Pages and Localsearch searches did not give a usable answer). Blush only shows as its old
Facebook and Instagram pages.

| Directory | Status | Listing URL | Login email | Keychain item |
|---|---|---|---|---|
| Yelp AU | pending review: listing created and claimed (email code), suburb only, hours, category Eyelash Extension & Eyelash Tinting, short description, no photos. Yelp says it will not appear until its moderators approve it. | https://www.yelp.com.au/biz/luxe-beauty-yanchep-yanchep (not live yet) · manage at biz.yelp.com.au | bec@luxebeautyyanchep.com | `luxe-dir-yelp` |
| Word of Mouth | needs Bec: the ABN. Account + listing created, email verified, suburb only, description saved. Word of Mouth then took it offline until an ABN is entered ("Add my ABN" button in its email of 29 Dec, link good for 30 days, or in the dashboard). | https://www.wordofmouth.com.au/reviews/luxe-beauty-yanchep (404 until the ABN is in) | bec@luxebeautyyanchep.com | `luxe-dir-womo` |
| Bing Places | needs Bec: verification. Signed in to Bec's existing Microsoft account by emailed code (passkey offer cancelled, nothing in the account changed). Import from Google needs her Google login, so a listing was added by hand: Eyelash service + Beauty & spa, phone, website. Bing's form insists on an address line, so "Yanchep" was typed there (shows as "Yanchep, Yanchep, WA 6035"). It is unpublished: the only verification Bing offered was a PIN by post. Easiest: Bec signs in at bing.com/forbusiness and uses "Import from your Google Business Profile" (instant verification), then deletes this hand-made draft. Hours and description not yet added. Checked 29 Dec: the draft has NO hide-address or service-area setting (Basic details, Additional details and Listing settings all looked at), and Bing says details cannot be edited until the listing is verified. Post PIN not requested. | not public · bing.com/forbusiness (bizid 7dd7c6b6-6da7-415b-9501-489aa99614ee) | bec@ (Microsoft account, sign-in by emailed code) | none |
| Bing Webmaster Tools | **verified 2026-12-29** by the root file `BingSiteAuth.xml` (keep that file on the site or Bing un-verifies it). Sitemap https://luxebeautyyanchep.com/sitemap.xml submitted: status Success, 29 URLs discovered, 0 errors, 0 warnings. Bing says reports take up to 48 hours to fill; indexed-page count not shown yet. No other setting changed. | bing.com/webmasters | same Microsoft account (emailed code) | none |
| Localsearch | needs Bec: her street address. Account made (emailed code, no password), name, business name and industry Eyelash Extensions & Tinting entered. The address step requires street number + name even with "Hide Address" on (hidden = only "Yanchep" shows). Resume at forbusiness.localsearch.com.au/create-profile, turn Hide Address ON. | none | bec@luxebeautyyanchep.com | none (passwordless) |
| Apple Business Connect | needs Bec: an Apple Account needs a code texted to her phone. Not attempted. Steps in section 5 item 3. | none | - | none |
| Yellow Pages + True Local | needs the ABN: one shared form (my.yellow.com.au/online-signup) lists on both. Requires ABN, last name and a business address. Choose "Suburb only" or "Do not display". Tick only the terms box. | none | - | none |
| Hotfrog AU | needs a human: sign-up answered "We could not check you are human" twice. hotfrog.com.au/register, then Add a business. | none | - | none |
| Cylex AU | needs a human: "I'm not a robot" box. cylex-australia.com/register-company | none | - | none |
| Brownbook | needs a human: listing form fills fine with no address, then the account step has an "I'm not a robot" box. brownbook.net/add-business | none | - | none |
| StartLocal | skipped: the form refuses to submit without a street address. | none | - | none |
| Fresha / Bookwell | skipped: booking platforms, Bec uses Square. | - | - | - |

Local places:

| Place | Status |
|---|---|
| yancheptworocks.com.au Business Directory (has a Beauty category, 10 local businesses) | Free basic listing, but the form on /business-listing/ is broken. Email info@yancheptworocks.com.au from Bec's address with name, category Beauty, phone. The $90/yr listing is the one with description + link: do not buy. |
| Local Business Guide (localbusinessguide.com.au, has a Yanchep page) | Free listing has no website link. Needs a human: "I'm not a robot" box on the first step. |
| Yanchep News Online local directory | skipped: paid ($120/yr). |
| City of Wanneroo Community Directory | skipped: community groups and welfare services only, not businesses. |
| Wanneroo Business Association directory | skipped: members only (paid membership). |
| wanneroo.city "Smart Ad" | Not tried. First ad is free after making an account; low value. |

What unlocks the most: **the ABN** (Word of Mouth goes live at once, Yellow Pages + True Local become
possible) and **Bec's Google login for ten minutes** (Bing Places import + Bing Webmaster import, both
instant). Check Yelp in a few days for approval.

Passwords: `security find-generic-password -s luxe-dir-yelp -a bec@luxebeautyyanchep.com -w` (same for
`luxe-dir-womo`). The Chrome profile used is kept at `/Volumes/Back Up/Mac mini offload/luxe-dir-chrome`
(holds the Yelp, Word of Mouth, Localsearch and Microsoft sign-ins).
