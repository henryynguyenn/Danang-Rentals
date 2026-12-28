# Da Nang Rentals: audit and roadmap

## Part 1. Audit of the current prototype

### A. Problems that block a public launch (fix first)

| # | Issue | Why it matters | Fix |
|---|---|---|---|
| 1 | **Customers cannot browse without signing in.** Listings are stored in the prototype's private database, and reading them requires a signed-in account with access. | Your customers would see an error or a sign-in wall. | Move to a public website with a real database and public read access for listings (see Part 2). |
| 2 | **The link is private.** Each page is visible only to you until you share it, and customers may need an account. | The current link is not a customer link. | Covered by item 1. For a quick test, share the page with your testers and check they can open it. |
| 3 | **No real web address, no search engine indexing.** | Expats find rentals through Google and Facebook; a claude.ai link does not rank. | Own domain (about USD 10 to 15 a year) on a free static host. |
| 4 | **Facebook auto-post cannot watch listings.** | The data is not reachable from outside the prototype. | Covered by the migration; the setup guide describes the tools. |
| 5 | **No backups or export.** Your listings live only in one platform. | A platform change or account problem could lose all data. | Nightly export from the database; keep photos in storage you control. |

### B. Legal, trust and safety risks (must be handled before ads)

| # | Issue | Risk | Action |
|---|---|---|---|
| 6 | **Real-estate brokerage and commission.** In Vietnam, real-estate brokerage is regulated (the 2023 Law on Real Estate Business). Taking a commission for connecting owners and brokers may need a licence or a licensed partner. | Fines and forced shutdown. | Get a Vietnamese lawyer's opinion before taking any commission. Decide if you act as a referral or advertising platform only. |
| 7 | **Personal data.** You store names, phone numbers and budgets of expats. Vietnam's Personal Data Protection Decree (13/2023) applies. | Fines; loss of trust. | Add a proper privacy policy, consent at the form, a deletion process, and restrict who can read requests (already limited to the owner). |
| 8 | **Fake listings and deposit scams.** These are common in the expat rental market. | Customers lose money; your brand is damaged. | Verify owners or brokers (ID and licence), show a "verified" badge only after checking, and warn customers never to pay deposits before a viewing. |
| 9 | **Using other agents' photos and text.** | Copyright complaints; Facebook can remove posts. | Require the owner to confirm they own or have permission for each listing. Add this confirmation to the editor. |
| 10 | **AI reading can be wrong.** It may misread price, bedrooms or district. | Wrong information leads to disputes. | Keep the review step before saving (already in place). Add a "last checked" date to each listing. |

### C. Functional and quality issues (fix in the rebuild)

| # | Issue | Fix |
|---|---|---|
| 11 | Each client can have only one help request (the request ID is the user ID). | Create a new request each time, with status. |
| 12 | The owner cannot mark a request as handled. | Add status (new, contacted, closed) so the owner can track them. |
| 13 | Deleting a listing leaves its photos in storage. | Delete photos with the listing. |
| 14 | Map pins are approximate when no coordinates are given. | Geocode the address (Google Geocoding has a free monthly credit; check current terms) and let the owner confirm the pin. |
| 15 | The street map cannot show many listings at once. | Use the Google Maps JavaScript API with markers once the site has its own domain and an API key. |
| 16 | The post image may not include photos if the browser blocks them. | Serve photos from your own domain with the correct headers. |
| 17 | Accessibility: some controls have no visible labels for screen readers. | Review with a checker such as WAVE before launch. |
| 18 | No analytics. | Add privacy-friendly analytics (for example Plausible or Google Analytics with consent) to see what expats search for. |

## Part 2. Roadmap: a basic middle-man platform

Keep it basic. Each phase should be useful on its own before the next starts.

### Phase 1 (2 to 4 weeks): public listing site
- Public listings, search, map, and the help request form.
- Owner panel: add, edit, show or hide, mark rented, footer and social links.
- Own domain, hosting, privacy policy, and backups.
- Recommended stack (free tiers at the time of writing; check current limits): **Supabase** (database, login, photo storage), **Netlify or Vercel** (hosting), **Google Maps Platform** (maps with a billing account and monthly credit).

### Phase 2 (4 to 6 weeks): owners and brokers
- Accounts for owners and brokers with verification.
- Brokers can claim or respond to listings and requests.
- Status flow: new request, matched, viewing booked, closed.
- Contact is shared only after the owner or broker accepts the request.

### Phase 3 (after legal review): commission
- Only after the licence question in item 6 is settled.
- Commission tracking, invoices, and dispute handling.
- Payments only through a licensed provider; avoid holding customers' money unless licensed to do so.

### Marketing (runs alongside Phase 1)
- Facebook page and Make scenario (see the setup guide).
- Paid ads: start small (for example USD 5 to 10 a day), target expats in Da Nang by language and interests, and measure cost per help request.
- Track a single number: help requests per week. That shows whether ads are working.

### Keeping it basic
- No banner ads, pop-ups, or sponsored listings in the first version.
- Three pages only: search, listing detail, help request. Owner tools are a separate area.
- Every extra feature must answer: does this help a customer find a home faster?

## Part 3. What I need from you to continue

1. Your choice: keep this prototype for testing, or start Phase 1 on a real domain.
2. A decision on the commission model, after you speak to a Vietnamese lawyer.
3. Your Facebook Page name and whether you have admin access.
