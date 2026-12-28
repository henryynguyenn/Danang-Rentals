# Audit v2: Da Nang Rentals prototype

Scope: the single-page prototype (danang-rentals-v3.html, version 5), the autopost tool, and the planning documents. This audit is based on reading the code and the platform rules. I could not run the page in a real browser from here, so the testing plan lists what must be checked by hand.

Severity: **Critical** = blocks public use or allows harmful content to stay visible. **High** = real risk to users or money. **Medium** = wrong behaviour that users will notice. **Low** = polish.

## 0. Mistakes I found in my own last delivery

| # | Issue | Severity | Status |
|---|---|---|---|
| 0.1 | The owner panel's headings (Help requests, Footer, Manage listings) and the manage-list container were corrupted by a faulty text replacement in the previous version. The manage list would have failed to load. | High | Fixed in this version. Lesson: test the page in a browser after every publish; I should have caught this before reporting it as done. |
| 0.2 | The v4 map change and several earlier edits were published without a browser check. | Medium | Process change: every publish now needs the smoke test in testing-plan.md. |

## 1. Critical: content safety (what you asked about)

| # | Issue | Why it matters | Fix |
|---|---|---|---|
| 1.1 | **Hidden listings are still readable.** "Hide" only removes a listing from the browse page. The listing data and its photo links are still stored in a public area, so anyone who knows the data path can still open them. | Nude or scam photos stay reachable after they are "hidden". This is the most serious gap. | Phase 1: store listings behind server-side access rules, and serve only approved listings through the server. Until then, use **Remove** (deletes the data) for anything illegal, and treat "Hide" as temporary. |
| 1.2 | **Banned accounts can still publish.** The ban is checked only in the browser, and the database rules still allow the account to write its own listings. | A banned account can keep posting. | Phase 1: enforce bans on the server. Until then, ban plus Remove on each listing. |
| 1.3 | **The automatic content check runs in the uploader's browser.** A modified page or a user who skips the check bypasses it. | The check is a helper, not a safeguard. | Move the check to a server function that runs before a listing is saved. |
| 1.4 | **Keyword lists are short and simple.** They miss slang, misspellings, emojis and Vietnamese written without accents in many forms. They also produce false alarms (for example "escort" in a non-sexual sense). | Some harmful listings get through; some good listings get held. | Expand lists with a Vietnamese content reviewer; keep a log of false alarms and misses; review weekly. |
| 1.5 | **AI photo check is not a guarantee.** It can miss content, and it can flag normal photos. | Same as 1.3. | Always keep human review for held items. Set a daily review routine (see testing-plan.md, section 6). |
| 1.6 | **Child sexual abuse material (CSAM) has a legal reporting duty.** | Any such content must be removed at once, not shown to anyone, and reported. Mishandling it is a serious criminal matter. | Before launch: write a procedure, report to the authorities, preserve the record as the law requires, and take legal advice in Vietnam. Do not view or download such material to check it; hide it and escalate. |
| 1.7 | **Reports need a signed-in account with Contributor access.** Visitors cannot report. | Reports from the public are blocked, which is the opposite of what a report button is for. | Phase 1: allow anonymous reports with rate limiting, and send each report to the moderation queue. |

## 2. High: security, privacy and money

| # | Issue | Fix |
|---|---|---|
| 2.1 | Contact details of every lister are public. Scrapers and scammers can collect them. | Show contact through an enquiry form or masked number in Phase 1. |
| 2.2 | Any signed-in account with Contributor access can publish without limit. There is no rate limit, no phone verification and no spam control. | Add phone verification (check Vietnam's rules on account verification with a lawyer), per-account limits and a daily cap. |
| 2.3 | Writes replace a whole account document. If the owner moderates an account at the same moment that account saves a listing, one change can overwrite the other. | Phase 1 uses one row per listing. |
| 2.4 | Owner's and members' commission details are kept in an admin-only area. The platform's rules keep it private, but the rules are only as good as their configuration. | Move commission and broker data to a database with proper row-level security (Phase 1). Keep commission off self-serve listings until then. |
| 2.5 | Photos and listing text may infringe other people's copyright, and an uploader can post someone else's photos. | Require the confirmation checkbox (done), keep a takedown process, and show a "report copyright" option. |
| 2.6 | No privacy policy, no terms of use, no personal-data deletion process. Vietnam's personal data rules apply to the names and phone numbers collected. | Write the policy and terms with a lawyer before any public launch. |
| 2.7 | Help requests and broker registrations store personal data, and the owner can read them. | Add a consent line (done for help requests); add deletion on request. |

## 3. Medium: functional problems users will notice

| # | Issue | Fix |
|---|---|---|
| 3.1 | Browse loads every listing from every account at once. It will become slow with a few hundred listings. | Pagination and server-side filters in Phase 1. |
| 3.2 | The map is a drawing, not a real street map, and coordinates may be approximate when no pin is set. | Real map with a maps service in Phase 1. Owners should always set a pin. |
| 3.3 | Members can edit and hide their listings, but a listing held by the scan cannot be published until a manager releases it. The member is not told why beyond a short message. | Show the reason and a way to contact the team. |
| 3.4 | Only one report per person per listing. Repeat reports are not counted. | Count unique reporters per listing. |
| 3.5 | Moderation lists show only the first 60 items. | Add paging and filters (new, reported, held, banned). |
| 3.6 | Facebook page link is set by default in the footer, but the page itself is not yet connected to posts. | Complete the autopost setup (see facebook-autopost-setup.md). |
| 3.7 | Mobile layout has not been tested on real phones. | Run the mobile tests in testing-plan.md. |

## 4. Low: quality

| # | Issue | Fix |
|---|---|---|
| 4.1 | The whole product is one 100 KB HTML file. Changes are risky and hard to review. | Rebuild in a proper project with separate files and tests (Phase 1). |
| 4.2 | Error messages are generic in several places. | Show the cause and the next step. |
| 4.3 | Some labels are in English only. Vietnamese users may need Vietnamese labels. | Add Vietnamese translations. |
| 4.4 | Accessibility (keyboard use, screen readers, colour contrast) has not been checked. | Check with WAVE or axe and fix the issues found. |

## 5. What this prototype is good for, and what it is not

**Good for:** showing the flow to a few testers, learning what owners and renters need, testing the wording of rules and forms, and checking the Facebook post format.

**Not good for:** taking real money, storing sensitive personal data, or running public ads. Public launch needs the Phase 1 backend, legal review, and the moderation procedure in section 1.

## 6. Priority fixes before any public launch

1. Server-side enforcement of hidden, banned and removed content (1.1, 1.2, 1.3).
2. Anonymous, rate-limited reporting (1.7).
3. Written procedure for illegal content, including CSAM (1.6), agreed with a Vietnamese lawyer.
4. Privacy policy, terms of use, and a personal-data deletion process (2.6, 2.7).
5. Phone verification and per-account limits (2.2).
6. Real map and paging (3.1, 3.2).
7. Full test pass from testing-plan.md on desktop and phone.
