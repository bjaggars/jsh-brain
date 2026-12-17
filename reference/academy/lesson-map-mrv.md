# MyRealtyVault campus · lesson map

## RE-SHOT 2026-12-14 for R32.0–R32.17 (the current state; the 11/12–11/13 notes below are history)

Film set: TEST, Harbor & Oak Realty, dev build at R32.17 run locally. **Film day is Thu 12/17/26**: the camera clock is pinned with `NOW=2026-12-17T08:40:00` (set in `run.sh`), and every film-set date before 11/25 was moved +35 days (`ops/DATE-SHIFT-2026-12-14.md`).
Run a capture with `./run.sh agent|home ops/<file>.json [functions to proxy]`. The recipes for this shoot are `ops/r*.json` (agent), `ops/rA*.json`, `ops/rB*.json`, `ops/rC.json` (second batch, `CAPDIR=capa`) and `ops/Rh_*.json` (homeowner). Recipes are read-only unless noted below.
Sign-in: agent with the current password (workspace file only); homeowner through a one-time TEST sign-in made in the database on the founder's word. Neither password was reset.
Real MLS listings are kept out of the camera: `shoot.py` answers `rpc/mls_search` and saved-search alerts with an empty list (founder 10/1).

| Path | Films | What changed from the 11/13 scripts |
|---|---|---|
| Agent · Module 1 | tour, needs, assistant, intro1 | Listings opens inside Deals; red number = Needs you; assistant answer no longer names one client |
| Agent · Module 2 | addclient, card, pipeline, a_msg, intro2 | "Search your book"; new client found by search (Nora Bennett); Import says CSV; capture `book_maya` |
| Agent · Module 3 | buyer, preapp, logtour, a_suggest, a_offer, intro3 | Stage row New→Closed, "swipe the row"; Update pre-approval; half-typed Log tour/Log offer kept; "Send 1 home to buyer"; "Write the letter" |
| Agent · Module 4 | newlisting, page, runlisting, intro4 | Seller's net + Enter the figures; Stage 3 of 9; star a photo for the hero; form filmed with 418 Sandhill Crane Court |
| Agent · Module 5 | request, calendar, intro5 | Change time or place (capture `cal_open`); request counts once; button "Add task" |
| Agent · Module 6 | closing, vault, intro6 | "Was to close Dec 5 · 12 days past"; Deadlines = dates still ahead (AF-19); vault lesson ends on Client vaults, nothing uploaded |
| Agent · Module 7 | form, campaign, results, intro7 | New form for 88 Heron Bend Drive; Paused workflow; Results shows recent emails and sign-ups (no "what to do next") |
| Agent · Module 8 | a_reports, a_card, a_look, a_connect, a_bench, a_help, intro8 | "3 means 3%"; Sign out = this device; Sign out everywhere (capture `sec`) |
| Agent | overview, wrap | pictures only |
| Homeowner · all | h_tour, h_afford, h_search, h_hood, h_docs, h_lender, h_sell, h_own, h_ask, h_cal, h_agent, h_intro1–5, h_overview, h_wrap | **`h_check` (Use your checklist) DROPPED — the checklist is off (founder 11/23).** New home: "Where you are" card, bottom bar Home · Homes · Ask MRV · Documents · More; links are "read-only"; walk-away lines say "(estimate)"; links list is under More → Share documents (capture `sd_links`) |

Film-set data added 12/14 (nothing deleted): client Nora Bennett with buyer profile, pre-approval, tracked home and one tour; a note on Maya Ellis; a showing request from "Jordan Avery" (Fri 12/18 11:00, confirmed, notify function stubbed); open house form for 88 Heron Bend Drive (published); homeowner calendar entry "Tour 305 Cypress Hollow Lane" Sat 12/19; Morgan Reed share link expiry moved to 12/31; Elena Park's draft offer dates moved to 12/21 and 1/22; listing 418 Sandhill Crane Court (a mistaken duplicate of 305 Cypress, renamed).
**Published 12/14/26 (founder: "Release it"):** 56 videos and posters in the Academy `films` bucket as `<mrv|mrh>-<l-id|intro-mN|overview|wrap>-r32.mp4/.jpg`; `jsh-academy` main f30c5bb sets `f` on every lesson and intro, `ovf` and the new `wf` (wrap file) per path. The next re-shoot of a lesson must use a new suffix (the CDN caches a name for 24 hours).
**Added after the re-shoot (founder 12/14: "do all of the not covered yet"):** `films_extra.py` (captures `capc/`). Published: Homeowner Module 5 · Sign in, and sign out (`h_signin`, recipes `ops/sx.json` signed out with `./run.sh anon`, `ops/sy.json`).
Also published 12/14: Homeowner Module 6 · Working with your agent (`c_intro`, `c_home`, `c_docs`, `c_sale` in `films_extra.py`; recipes `ops/cb.json` with `./run.sh buyer`, `ops/cs.json` with `./run.sh seller`) and Agent Module 3 · Search the MLS for your buyer (`a_mls` in `films_extra_a.py`; `MLS_FAKE=1 CAPDIR=capa ./run.sh agent ops/mx.json` — results are three film-set listings, never real MLS data).
Film-set data for these: confirmed showing for Ian & Leah Sorensen Sat 12/19 10:00; "Pre-approval letter" added to their vault by Ava, with a link to Harbor Title Co. ending 12/24; Simone Archer made the seller on 418 Sandhill Crane Court (her live sale).
Also published 12/14: Agent Module 9 · Run a brokerage (`intro9`, `o_start`, `o_agents`, `o_office` in `films_extra_o.py`, captures `capo/`, recipes `ops/o1.json`–`o6.json` with `./run.sh broker`). Filmed on a NEW made-up TEST office, Magnolia Park Realty (broker Nina Calloway, nina.calloway@example.com; agents Marcus Bell, Priya Shah; Jenna Ortiz invited). `o_needs` and `o_start` show the workspace BEFORE it became a brokerage and cannot be re-captured on this office: make another solo workspace to re-shoot them. The invite needs `office-invite` proxied to TEST. Finding AF-21.
Founder 12/15: Module 9 is OPTIONAL (`opt:true`, `optFor` on the module in curriculum.js): it does not count toward completion or the certificate, and the wrap-up follows Module 8. Mission Control: skip (founder).
## NEXT SHOOT — Wendy's requests (founder 12/15 21:36: "let's do all of it. Use stand in data."; optional lessons inside the modules they belong to)
Source list: myhomevault docs/BRAIN/wendy-book-build-charter.md (25 rows), WENDY-CHANGELOG.md (her guide, sections 1–10), STATE/BOARD notes, chat "Wendy's logged defects". Her live request inbox (prod) was NOT read.
Mark each new lesson `opt:true` on the LESSON (the app and manifest already skip `l.lock`; add `l.opt` handling like the module `opt`, or put them in optional modules) so certificates are unaffected.
22 lessons, none shot yet:
- Marketing: (1) create a campaign start to finish (2) block editor (3) bring in a Flodesk campaign — forward to studio@in.myrealtyvault.com, paste a link, or PDF (4) groups and audiences (5) build a workflow (6) templates: save, reuse, share to the office (7) brand kit: logo, colors, fonts, signature (8) ask for a testimonial
- Listings: (9) reverse prospecting — Listing → Agents for this listing; film with a MADE-UP report, stop at the email preview, NEVER press Send (real agents on TEST)
- Clients: (10) households / co-buyers on one card (11) merge duplicates (12) import your book (13) follow-up interval (14) Agents section (referral, co-op)
- Deals, documents, voice: (15) run the vault by voice (16) deadlines pulled from a contract + ask the assistant about an uploaded file (17) land-only and rental buyers (18) Year in Review
- Office: (19) deactivate an agent and hand off (film on Magnolia Park Realty)
- Stand-in data, say plainly what she sees once connected: (20) post on social media (SocialPublish.jsx, Meta) (21) SkySlope (22) send from your own mailbox (Outlook)
FOUND 12/15: on a phone, Marketing → Emails says "Designing from scratch or importing a design? Do that on your computer". So lessons 1–7 must be filmed at COMPUTER size. shoot.py and render.py are phone-only (443×960 capture, phone frame + zoom panel): add a desktop capture size and a wide layout to render.py first, test on one lesson, show the founder.
DONE 12/15 22:40: computer-size mode. `WIDE=1` on shoot.py (1280x880 capture, x2) and render.py (500-wide screen + zoom); lessons in `films_wide.py`, captures `capk/`. Lesson 1 `k_campaign` rendered (out/MRV_Lesson_Create_a_marketing_campaign.mp4, 1:18), sent to the founder for his OK, NOT published. Its draft campaign "Price improved · 88 Heron Bend Drive" exists on the film set; the audience pick is not saved between visits, so recipes click Send to again. NEVER click "Yes — send it".
OPEN with founder: the film set's brand kit logo reads "BRIJE custom homes" (a real brand) and shows in every email design on film.
Also 12/15: `closing` re-recorded for R32.18 (Late group), published as mrv-l-closing-r33.
12/15 23:40 founder "Swap it and go": film-set brand kit renamed Harbor & Oak Realty with a made-up logo (film-mrv/harbor-oak-logo.png, hosted on the app's image host; brand_kits eb26293d, old logos were /brand/brije/*). The published phone lesson `campaign` (and any shot showing an email or workflow thumbnail) still shows the old logo: RE-RECORD `campaign`, check `results`.
PUBLISHED 12/15 (optional, `opt:true` + `wide:true` on the lesson; file suffix -r33): `k_campaign`, `k_editor`. Lessons 3–22 still to film.
Not built, no video: Outlook reply auto-log; live call notes; scanned contracts; emailing the closed-sales agent list (waits on Stellar).
Find a video (shipped 12/15, jsh-academy): search box on each MRV path (`findVideos` in app.js) and `public/lessons.json` (built by tools/manifest.mjs) at https://academy.jshinnovations.com/lessons.json for the MRV Help bot and assistant; deep link format `https://academy.jshinnovations.com/#mrv-l-<id>` / `#mrh-l-<id>`.

Findings logged: myhomevault `docs/BRAIN/BOARD.md` → Academy film-set findings AF-19, AF-20.
Not covered still: MLS search results, Outlook and SkySlope connections, tab order, team and broker features (invited agent = taken seat), client-with-agent screens ("Coming up", "Links your agent sent", Net proceeds on a client's sale page), iPhone-app-only behaviour (Maps, in-app Documents and How To), sign-in messages, Mission Control.

---
# HISTORY — first recording

## Agent path · lesson map (11/12–11/13)

Recorded 2026-11-12/13 on TEST (`xhntyqjhvvadtavtszgi`), film-set tenant Harbor & Oak Realty, agent Ava Marshall. Dev branch build of `bjaggars/myhomevault` run locally.

Every lesson is defined in `film/../film-mrv/films.py` (one dict per film: capture, highlight, tap, headline, narration). `shoot.py` drives the app and saves captures with element boxes; `render.py` builds the film. `ops/` is the record of every action taken on the film set.

## Films

| Module | Film | Captures it depends on |
|---|---|---|
| Module 1 · Your day on one screen | Find your way around (`tour`) | home, listings_panel, office |
| Module 1 · Your day on one screen | Clear what needs you (`needs`) | home, needs_panel, attention, digest |
| Module 1 · Your day on one screen | Ask your assistant (`assistant`) | needs_panel, ask, ask_answer, home, mic |
| Module 2 · Clients | Add a client (`addclient`) | home, clients_panel, add_blank, add_filled, add_done |
| Module 2 · Clients | Work a client card (`card`) | book, card, card_note, card_saved, card_hist |
| Module 2 · Clients | Your book, pipeline and import (`pipeline`) | clients_panel, book, pipeline, reach, import |
| Module 3 · Buyers | Start a buyer profile (`buyer`) | home, buyers_panel, buyer_blank, buyer_top, buyer_bottom, buyer_created, bp |
| Module 3 · Buyers | Log a pre-approval and track a home (`preapp`) | buyers_list, bp, pre_filled, pre_saved, track_filled, track_saved |
| Module 3 · Buyers | Log a tour (`logtour`) | track_saved, tour_filled, tour_saved, bp |
| Module 4 · Listings | Create a listing (`newlisting`) | home, listings_panel, nl_blank, nl_top, nl_bottom, listings4 |
| Module 4 · Listings | Photos, story and the listing page (`page`) | nl_actions, ep_photos, ep_story, ep_save, ep_saved, lp_top, lp_2 |
| Module 4 · Listings | Log a showing and change the price (`runlisting`) | hb_detail, hb_actions, hb_showing, hb_price |
| Module 5 · Showings and calendar | Confirm a showing request (`request`) | lp_top, needs_panel, req, req_done, cal_list |
| Module 5 · Showings and calendar | Use the calendar and add a task (`calendar`) | show_panel, cal_week, cal_list, cal_new, cal_task |
| Module 6 · Closings and documents | Follow a closing (`closing`) | home, closings, closing_detail, deadlines, attention |
| Module 6 · Closings and documents | Add a document to a client's vault (`vault`) | home, docs_panel, vault_filled, vault_done, vaults |
| Module 7 · Marketing | Create an open house sign-in form (`form`) | home, mkt_panel, forms, form_pick, form_draft, form_live |
| Module 7 · Marketing | Create a just listed email (`campaign`) | mkt_panel, emails, camp_moment, camp_ready, camp_made |
| Module 7 · Marketing | Workflows and results (`results`) | mkt_panel, flows, results |
| Module 1 · Your day on one screen | Your day on one screen (`intro1`) | home, attention, ask_answer |
| Module 2 · Clients | Clients (`intro2`) | book, card_note, pipeline |
| Module 3 · Buyers | Buyers (`intro3`) | bp, pre_saved, tour_saved |
| Module 4 · Listings | Listings (`intro4`) | listings4, lp_top, hb_actions |
| Module 5 · Showings and calendar | Showings and calendar (`intro5`) | req, cal_list |
| Module 6 · Closings and documents | Closings and documents (`intro6`) | closing_detail, deadlines, vaults |
| Module 7 · Marketing | Marketing (`intro7`) | mkt_panel, form_live, camp_made, results |
| Start here | MyRealtyVault for agents (`overview`) | home, attention, card, bp, lp_top, cal_list, vaults, camp_made, ask_answer |
| Agent path complete | You are ready (`wrap`) | home, attention |

## Film-set data created for the lessons (TEST only)

- Royalty-free Pexels photos on the three seeded listings and the new one (`property_photos`, `properties.photo_url`).
- Client Elena Park (buyer profile, pre-approval with Gulf Coast Lending, tracked home 2204 SE 9th Street, one logged tour).
- Listing 305 Cypress Hollow Lane for seller Owen Bradley (story, highlights, three photos; sqft set by hand because the form dropped `1,860` with a comma).
- A note on Maya Ellis, a logged showing with feedback on 88 Heron Bend Drive, a confirmed showing request, one task, one sample PDF in Owen Bradley's vault, an open house sign-in form (published), one draft just listed campaign (never sent).
- Nothing was emailed or texted. Netlify functions are stubbed in `shoot.py`; only `landing-page`, `assistant`, `compose-campaign` and `render-campaign` were proxied to the TEST site, each for one capture.
- A real person's name that exists in the film-set tenant is masked on screen as Jordan Avery (see `MASK` in `shoot.py`). The record itself was not changed.

## Product findings while filming (for the MRV robot)

1. New listing form: Sqft typed as `1,860` is saved as empty. Either accept commas or reject with a message.
2. Ask your assistant: answers that contain a markdown table show the raw pipes and dashes on the phone.
3. Campaign review shows `Rendered in undefinedms` when the render call has not returned.
4. Listing detail says `For sale, 6 days on market` on a listing created today (the public page too).
5. Form editor on a phone is a desktop layout squeezed into the screen; the lesson skips editing for that reason.
6. The film-set tenant holds a client record with the founder's real name and a family email address. Rename or remove it from the film set.
7. Pre-approval form placeholders name a real lender (`Synovus Mortgage`, `loans@synovus.com`).
8. Tapping a later stage on a buyer's step bar (Inspection) made no change and gave no message.

## Homeowner path (recorded 2026-11-13)

Scripts in `film-mrv/films_home.py`, captures in `caph/`. Filmed as the film-set homeowner Jordan Avery (no agent attached). Render with `FILMS=films_home python3 render.py all`; capture with `STATE=state.home.json CAP=caph python3 shoot.py ops/h*.json`.

| Module | Film | Captures it depends on |
|---|---|---|
| Module 1 · Your vault | Find your way around your vault (`h_tour`) | home, home2, home3 |
| Module 1 · Your vault | Use your checklist (`h_check`) | home, check, check_done, check2 |
| Module 2 · Buying a home | Work out what you can afford (`h_afford`) | home, afford, home2, mort, mort2 |
| Module 2 · Buying a home | Search for homes and save the ones you like (`h_search`) | home2, search, search2, search3, saved, rate, rate_done |
| Module 2 · Buying a home | Check a neighborhood (`h_hood`) | hood, hood2, hood3 |
| Module 3 · Your documents | Keep your documents in your vault (`h_docs`) | home2, docs, doc_add, doc_saved |
| Module 3 · Your documents | Share documents with a lender (`h_lender`) | home2, lender, lender2, lender3, lender_links |
| Module 4 · Selling and owning | Thinking of selling (`h_sell`) | home, sell, sell2, walk |
| Module 4 · Selling and owning | Your home and its records (`h_own`) | home, own, myhome1, myhome2, own2, tax, maint |
| Module 5 · Help, and your agent | Ask MRV (`h_ask`) | home, ask, ask2 |
| Module 5 · Help, and your agent | Keep your dates on My calendar (`h_cal`) | home3, cal, cal1, cal2 |
| Module 5 · Help, and your agent | Add your agent (`h_agent`) | home3, agent, rate_done |
| Module 1 · Your vault | Your vault (`h_intro1`) | home, check |
| Module 2 · Buying a home | Buying a home (`h_intro2`) | afford, rate_done, hood3 |
| Module 3 · Your documents | Your documents (`h_intro3`) | doc_saved, lender_links |
| Module 4 · Selling and owning | Selling and owning (`h_intro4`) | walk, myhome2 |
| Module 5 · Help, and your agent | Help, and your agent (`h_intro5`) | ask2, agent, cal2 |
| Start here | MyRealtyVault for homeowners (`h_overview`) | home, check, afford, rate_done, lender_links, walk, ask2 |
| Homeowner path complete | Your vault is ready (`h_wrap`) | home, check_done |

### Film-set data created for the homeowner lessons (TEST only)

- Two saved homes (305 Cypress Hollow Lane, 88 Heron Bend Drive) with film-set details and Pexels photos; one rated Love it with a note.
- One checklist step marked done; one sample PDF (Homeowners insurance policy) in Documents; a home on file (2714 Laurel Run Drive); one calendar entry.
- One lender share link to `loans@example.com` (Gulf Coast Lending). TEST reported that the email did not go out; the link exists and is listed.
- Check a neighborhood was run once for a public building's address (110 SE Watula Ave, Ocala). Add your agent was filled in but not submitted.
- Functions proxied to the TEST site for single captures: `link-preview`, `home-data`, `packet-create`, `ask-vault`.

### Product findings while filming the homeowner path

9. Saving our own listing page by link (`/l/<slug>`) lands as `Price not listed · Address unknown`; link preview does not read MyRealtyVault's own pages.
10. My home: a purchase date entered as Jun 14 shows as Jun 13 (time-zone shift on a date-only field).
11. The buying checklist says `1 of 24` on its own page and `1 of 25` on the vault home.
12. Share with a lender on TEST: `The link was created, but the email didn't go out` for an example.com address. Expected on TEST, but the two-line message reads like a failure.

## Agent path, second batch (recorded 2026-11-13)

Scripts in `film-mrv/films_agent2.py`, captures in `capa/`. Render with `FILMS=films_agent2 python3 render.py all`. Adds one lesson to Module 2, two to Module 3, and a new Module 8 (Your office) with its intro.

| Module | Film | Captures it depends on |
|---|---|---|
| Module 2 · Clients | Email or text a client (`a_msg`) | mail0, mail1, text1 |
| Module 3 · Buyers | Suggest a home to your buyer (`a_suggest`) | bp, suggest, suggest_done |
| Module 3 · Buyers | Draft an offer (`a_offer`) | bp, offer1, offer2, offer3, offer5, offer4 |
| Module 8 · Your office | Read your reports (`a_reports`) | reports, week, comm, comm2, comm3 |
| Module 8 · Your office | Set up your card (`a_card`) | profile, card0, card1 |
| Module 8 · Your office | Choose your look (`a_look`) | profile, look, look_dark, home_dark |
| Module 8 · Your office | Put your showings on your own calendar (`a_connect`) | profile, conn, weekly0, weekly |
| Module 8 · Your office | Build your bench (`a_bench`) | profile, bench0, bench1, bench2 |
| Module 8 · Your office | Get help and send feedback (`a_help`) | help, help2 |
| Module 8 · Your office | Your office (`intro8`) | reports, look, bench2 |

Film-set changes (TEST): one suggested home and one draft offer on Elena Park; profile card filled in for Ava Marshall; Grace Whitfield's commission percent corrected from 0.03 to 3 through the app; Dana Whitlock (Gulf Coast Lending) added to the bench. Weekly summary was switched to Monday for the capture and switched back to Off. Dark and Gold were previewed and not saved.
Not filmed on purpose: MLS search results (TEST holds real MLS listings and photos; founder ruling 10/1 keeps other brokerages' MLS photos out of our films). Still not covered: Outlook and SkySlope connections, sign-in and security, tab order, team and broker features.
Defects from all three batches are logged in the MRV Brain: `myhomevault/docs/BRAIN/BOARD.md` → Academy film-set findings (AF-1 to AF-16).

PUBLISHED 12/16 (optional, computer-size, suffix -r33): `k_workflow` (Build a workflow that sends by itself), `k_groups` (Groups: choose who gets your emails), `k_templates` (Save a design and use it again), `k_brand` (Your brand: card, logo, look, and signature). Re-recorded with the Harbor & Oak logo: `campaign` -> mrv-l-campaign-r33, `results` -> mrv-l-results-r33.
NOT FILMED: "Bring in a Flodesk campaign" (Import a design) waits on myhomevault BOARD AF-22 (raw character codes on the screen).
Film-set data added 12/16 (TEST, Harbor & Oak): draft workflow "New buyer check-in" (never published); template "Harbor price improved"; automatic group "Hot leads" (temperature is hot); "New client welcome" email preview picture refreshed (workflow still paused). The Ready campaign "Open house - 1420 Live Oak Court" has Hot leads ticked as its audience; never send it.

PUBLISHED 12/16, second batch (optional `opt:true`, phone-size, suffix -r33; scripts in film-mrv/films_wendy.py, captures capw/):
M2 `w_testi` Ask a client for a testimonial · `w_follow` Set how often to follow up · `w_house` Put a couple on one card · `w_merge` Merge a duplicate client · `w_import` Import your whole book · `w_agents` Keep other agents in your book
M3 `w_land` Buyers for land or a rental · M4 `w_reverse` Reach the agents for your listing · M6 `w_deadlines` Pull deadlines from a contract (file mrv-l-w_deadlines-r33b)
M8 `w_year` Your Year in Review · `w_sky` Connect SkySlope · `w_outlook` Send from your own Outlook · M9 `w_handoff` When an agent leaves: hand off their book
NOT FILMED: "Post on social media" waits on BOARD AF-23 (Social tab cannot make the post). "Bring in a Flodesk campaign" waits on AF-22. "Run the vault by voice" cannot be recorded in this studio: the assistant only takes a typed command after it stops listening, and it never stops without a real microphone.
HOW THE STAND-INS WERE MADE (TEST only):
- SkySlope and Outlook: modules skyslope_sync / mailbox_send / social_publish were switched on for Harbor & Oak during the capture and are OFF again (tenant_modules rows exist, enabled=false). Ava's tm_provider and ms_mailbox_email were set for the capture and are null again. The SkySlope note and "Needs your eye" row came from a stand-in function answer (FN_BODY); no SkySlope account was touched and nothing was stored.
- Reverse prospecting: ten made-up agents (member ids FILM0001-FILM0015, example.com) on listing 418 Sandhill Crane Court. Nothing was sent.
- Contract deadlines: a made-up one-page PDF (film-mrv/data/Sample-contract-...pdf, marked TRAINING SAMPLE) filed on 418 Sandhill Crane Court; the TEST function read it for real; four deadlines saved (they also sit on Ava's calendar as tasks).
- Year in Review: six made-up closed transactions for 2026 (three with sold listings at 77 Paddock Trail, 31 Fox Hollow Court, 12 Azalea Park Lane; three with accepted offers). This changes film-set counts: Listings Closed 3, Buyers Closed 4, Offers 5.
- Clients: testimonials for Grace Whitfield, Caleb Brooks, Owen Bradley (Maya Ellis has one pending request); Nora Bennett is now a household with Chris Bennett and follows up every 7 days; a duplicate "Nora Bennet" was created and merged; new buyer Reese Calder (land).
- Magnolia Park Realty: five made-up contacts owned by Marcus Bell. He was NOT deactivated.
- Marketing: draft campaign "Just listed · 2117 Magnolia Ridge Way".
shoot.py: new op ["file", css, path]; links on screen now read myrealtyvault.com.

PUBLISHED 12/16 evening (suffix -r34, filmed on R32.20 = TEST only until the founder's "release"): M8 `w_voice` Run your day by voice (typed commands; phone) · M7 `k_social` Post a listing on Facebook and Instagram (computer-size; Page connection is a stand-in answer, Post now never pressed) · M7 `k_import` Bring in a design from Flodesk (computer-size; made-up PNG data/spring-open-house-note.png). All 22 of Wendy's requested lessons are now published.
To film the voice panel locally, remove React.StrictMode from src/main.jsx for the run (never commit it) and stub speechSynthesis.speak so the answer stays on screen (ops/kv5.json).
Film-set data added: template "Spring open house note"; a voice note on Maya Ellis; a social render on "Just listed · 2117 Magnolia Ridge Way". social_publish is OFF again.
OWED RE-RECORDS from R32.19 release note: "Add a document to a vault" (Scan → Add another page), "Work a client card" (Archive button), "Start a buyer profile" (two relabelled fields), any lesson showing a client text preview ("Agent, Office: …"); "Create a just listed email" only if the greyed Create button is on film.

RE-RECORDED 12/16 for R32.19 (suffix -r34): `card` (new last beat: Archive in the pencil panel), `buyer` (Looking for / Areas labels; now filmed on Pat Nguyen, whose buyer profile was created), `vault` (new beat: Scan with camera, Add another page, "2 pages — filed as one PDF"; stand-in pages data/disclosure-page-1/2.jpg, not uploaded). `a_msg` re-captured and unchanged on screen (the text composer shows no "Agent, Office:" lead), so not re-published. The voice note on Maya Ellis was back-dated to 12/12 so her History still leads with the meeting note. Recipes: ops/x_a, x_b, x_b3, x_c, x_v, x_v3.
