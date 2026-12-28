# Testing plan: Da Nang Rentals

Use this plan on every publish. Record each result as **Pass**, **Fail** (with a short note and a screenshot), or **Blocked** (with the reason). A release needs all **Critical** tests to pass.

## 1. Test accounts and setup

Create these accounts before testing. Use test names and test phone numbers. Never use real customers' details.

| Role | Account | How to set up | Used for |
|---|---|---|---|
| Visitor | none (signed out) | Open the link in a private window | Browse, detail view, sign-in prompts |
| Client | Client A | Sign in, no other setting | Help request, report a listing |
| Member | Member B (owner) | Sign in; give Contributor access in the share menu | Upload, edit, hide and remove own listings |
| Member | Member C (broker) | Sign in; Contributor access; submit broker registration | Upload as broker, commission access |
| Platform team | you (owner) | Owner account | Moderation, approvals, footer, bans |
| Banned | Member D | Member D uploads a listing first, then the owner bans it | Ban tests |

Devices: one desktop browser (Chrome), one phone (Android Chrome or iPhone Safari), one tablet if possible. Note the browser version on each test run.

Test data: keep a short list of fake listings with clear names, for example "TEST 1BR River view", so they are easy to find and remove afterwards.

## 2. Smoke test (run after every publish, about 10 minutes)

| ID | Step | Expected | Critical |
|---|---|---|---|
| S1 | Open the link signed out | Page loads, header and footer show, no red error | Yes |
| S2 | Owner panel headings show | Manage listings, Moderation, Member registrations, Footer all visible | Yes |
| S3 | Map shows on Browse | Drawn map of Da Nang with pins; no blank white box | Yes |
| S4 | Open one listing | Detail opens with photos, price, contact, "Report" button | Yes |
| S5 | Search with a district filter | Results change; empty state shows when no match | Yes |
| S6 | Sign in as Member B, open Upload listing | Editor shows; Commission fields are hidden | Yes |
| S7 | Save a test listing as Member B | Success message; listing appears on Browse | Yes |
| S8 | Owner sees listing in Moderation | Listing appears in the Moderation list | Yes |
| S9 | Submit a help request as Client A | Thank-you message; request appears in owner panel | Yes |
| S10 | Report the test listing as Client A | "Reported. Thank you." shows | Yes |

If any Critical smoke test fails, stop. Do not share the link.

## 3. Functional tests

### 3.1 Visitor and search
| ID | Test | Expected |
|---|---|---|
| F1 | Filter by each district | Only listings from that district show |
| F2 | Filter by each view (No view, River, Sea, Garden, Other) | Only matching views show |
| F3 | Min and max price | Results stay inside the range; a min above max shows no results, with no error |
| F4 | Bedrooms (min) | 2+ shows only listings with 2 or more bedrooms |
| F5 | Furnished and Pets checkboxes | Results narrow correctly |
| F6 | Sort by price, both directions | Order is correct |
| F7 | Reset filters | All filters clear and results return |
| F8 | Hidden, rented or banned listing | Does not appear on Browse (see 6.3 for the limit of this check) |
| F9 | Click a map pin | Opens the same listing as the card |
| F10 | Location button above the map | Opens the listing |

### 3.2 Listing detail
| ID | Test | Expected |
|---|---|---|
| D1 | All fields show | Title, district, address, price, type, bedrooms, bathrooms, area, view, furnished, pets |
| D2 | Listed by and contact | Lister name, label (Owner, Owner representative or Broker) and contact show |
| D3 | Contact is a link when it starts with https | Opens in a new tab |
| D4 | Google Maps link | Opens Google Maps at the pin |
| D5 | Commission is not shown to a visitor or client | Commission text does not appear anywhere |
| D6 | Commission shows to an approved broker on an owner listing | Shows under the description |
| D7 | Commission does not show to an approved broker on a broker listing | Does not show |
| D8 | Close with the X, the Esc key and by clicking outside | Modal closes each time |

### 3.3 Upload (member)
| ID | Test | Expected |
|---|---|---|
| U1 | Save with title missing | Error: title and rent required |
| U2 | Save with contact missing | Error: contact required |
| U3 | Save without the permission checkbox | Error asks to confirm permission |
| U4 | Save with everything filled | "Published" message; listing shows on Browse |
| U5 | Fill from text (Vietnamese example "1PN, 10tr, view song Han") | Bedrooms 1, price about $385 (10,000,000 ÷ 26,000), view River; check the form before saving |
| U6 | Add three photos | Photos show in the form, then on the listing card and gallery |
| U7 | Remove a photo before saving | Photo disappears; it is not on the saved listing |
| U8 | Edit own listing | Changes show after save; other listings are unchanged |
| U9 | Hide own listing | Listing disappears from Browse; "Show" brings it back |
| U10 | Mark rented | Listing disappears from Browse |
| U11 | Delete own listing (two clicks) | Listing is gone; one click only shows "Confirm delete" |
| U12 | Upload with the scan flagging the listing | Message says it is held for a check; listing is not on Browse |
| U13 | Two browser tabs, same member, edit different listings | Both changes survive (known risk, see audit 2.3; record the result) |

### 3.4 Owner (platform team)
| ID | Test | Expected |
|---|---|---|
| O1 | Add a platform listing with commission | Listing shows; commission is saved for brokers only |
| O2 | Edit a platform listing | Changes save |
| O3 | Show or hide a platform listing | Visibility changes on Browse |
| O4 | Mark rented | Listing leaves Browse |
| O5 | Delete a platform listing | Listing and its commission are removed |
| O6 | Footer save with a valid https link | Footer updates for everyone |
| O7 | Footer save with a non-https link | Error asks for https |
| O8 | Approve a broker registration | Status shows Approved for that broker |
| O9 | Revoke a broker | Commission no longer shows for that broker |

### 3.5 Help requests and registration
| ID | Test | Expected |
|---|---|---|
| H1 | Help request with name and contact | Thank-you message; request in owner panel |
| H2 | Help request with name missing | Error: name and contact required |
| H3 | Help request privacy line | Visible under the form |
| H4 | Broker registration | Pending status shown; owner sees it |
| H5 | Visitor without sign-in opens a registration tab | Prompt to sign in; no crash |

## 4. Moderation and reporting

| ID | Test | Expected | Critical |
|---|---|---|---|
| M1 | Client reports a listing with reason "Scam or fake listing" | Thank-you message; report counted in Moderation | Yes |
| M2 | Same client reports the same listing again | Button shows "Reported. Thank you." and cannot be used again | No |
| M3 | Report button when signed out | Prompt to sign in; no report sent | No |
| M4 | Moderation list puts reported items first | Reported and held items are at the top | Yes |
| M5 | Owner clicks "Check now" on a listing | Scan result shows (risk and categories) or an error message if the check cannot run | No |
| M6 | Owner hides a member listing | Listing disappears from Browse; member sees "Hidden by platform team" | Yes |
| M7 | Owner restores a hidden listing | Listing returns to Browse | No |
| M8 | Owner removes a member listing | Listing is deleted; member's list no longer shows it | Yes |
| M9 | Owner resolves reports | Reports leave the attention list | No |
| M10 | Owner bans a member account | Member cannot publish (message shown); listings leave Browse | Yes |
| M11 | Owner unbans the account | Member can publish again | No |
| M12 | Test content: a keyword from the list ("escort") in a test listing | Listing is held automatically and shows Check reason | Yes |
| M13 | Test content: a scam phrase ("deposit before viewing") | Shows as medium risk; not held unless a strong keyword is also present | No |

**Test content rules:** use only harmless test text. For M12 use the word alone in the title of a test listing; never create or store real sexual or illegal material for testing. For image checks, use normal apartment photos only. If a tester finds real illegal content, follow the procedure in audit-v2.md (section 1.6), do not download or forward it, and report it to the platform lead at once.

## 5. Security and abuse tests (run before any public launch)

| ID | Test | Expected |
|---|---|---|
| X1 | Signed-out visitor tries to publish (any route) | Blocked |
| X2 | Client tries to edit another person's listing | Blocked |
| X3 | Member tries to edit a platform listing | Blocked |
| X4 | Member tries to read another member's reports or registrations | Blocked |
| X5 | Banned account tries to publish through the page | Blocked (the page check); record whether the database also blocks it (audit 1.2) |
| X6 | Non-owner opens the owner panel by changing the page | No owner data loads |
| X7 | Paste a script tag into title or description | Shown as text, never runs |
| X8 | Link in contact that is not https | Shown as text, not a link |
| X9 | Very long text in title and description | Trimmed without breaking the page |
| X10 | Rapid repeated publishing (20 in a minute) | Note the result; the system must not crash (rate limit is a Phase 1 item) |

For X1 to X5, use a second browser profile and, if possible, a tool such as the browser's developer console. Record the exact result. Any success means a Critical bug.

## 6. Daily moderation routine (platform team)

1. Open Moderation. Check the "need attention" count.
2. Work from the top: reported items first, then held items, then hidden items.
3. For each item, decide: keep (Restore or Show), hide (Hide), or delete (Remove). Ban the account only for clear and repeated breaches.
4. Resolve the reports you have handled.
5. Note any missed item and any false alarm in a simple log (date, listing, what happened). Review the log each week to improve the keyword lists.
6. Respond to help requests and broker registrations.

Target: every report looked at within 24 hours. Illegal content is removed at once, as soon as it is seen.

## 7. Mobile and layout tests

| ID | Test | Expected |
|---|---|---|
| L1 | Phone portrait: header, tabs, filters, cards | Readable, no horizontal scrolling |
| L2 | Phone: open the listing and scroll the photos | Modal scrolls; close button reachable |
| L3 | Phone: owner editor | Fields usable with the keyboard open |
| L4 | Tablet landscape | Two-column layout works |
| L5 | Map on phone | Pins tappable; labels readable |
| L6 | Text size at 200% zoom | No text cut off in cards and forms |
| L7 | Dark mode (phone and desktop) | All text readable; no white box |

## 8. Accessibility checks

| ID | Test | Expected |
|---|---|---|
| A1 | Tab through the page with the keyboard | Focus is always visible |
| A2 | Enter key opens a listing card and a map pin | Opens the detail |
| A3 | Screen reader reads form labels | Each field has a label |
| A4 | Colour contrast of pills and small text | Readable (check with WAVE or axe) |

## 9. Automatic checks (run before every publish)

- Syntax check of the page script: `node --check` on the extracted script. This was done for the current version and passed.
- Autopost tool dry run: `python autopost.py listings.sample.json`. Output images and captions must be created, with no errors.
- Link check: every link on the page returns a working page.

## 10. Bug severity and release decision

| Severity | Meaning | Release rule |
|---|---|---|
| Critical | Harmful content visible or stays up; data exposed; core flow broken | Do not release |
| High | Wrong results, money or personal data at risk, a feature unusable | Release only with a written workaround |
| Medium | Feature works but is confusing or slow | Release; fix in the next round |
| Low | Visual or wording issue | Release; log it |

Release record (copy for each publish): date, version, tester, browser and device, smoke test result (S1 to S10), critical test results, open bugs with severity, decision.

## 11. Known limits of this test plan

- The prototype cannot be run automatically from here. These tests are manual. In Phase 1, add automated end-to-end tests (for example Playwright) for the smoke test and the moderation flow.
- Security tests (section 5) need a second person to try them. Do not test against real customer data.
- Real moderation quality (how many harmful items are caught) can only be measured with live use and a weekly log review.
