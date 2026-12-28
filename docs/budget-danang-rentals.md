# Budget estimate: Da Nang Rentals

**Read this first.** These are planning estimates, not quotes. Prices for cloud services, ads and Vietnamese services change often. Check each provider's pricing page before you commit. VND figures use about 26,000 VND per USD.

## 1. Assumptions

| Item | Assumption |
|---|---|
| Listings | 100 live at launch, growing to 500 in year one |
| Photos | 8 per listing, compressed to about 300 KB each (about 2.4 MB per listing) |
| Visitors | 3,000 a month at launch, 10,000 a month later |
| Photo traffic | About 20 photos viewed per visitor, about 60 GB a month at 10,000 visitors |
| Help requests | About 20 a month at launch |
| Team | You plus one part-time developer for maintenance |

## 2. Storage sizing (data, photos, content)

| Item | Size | Free tier | Paid tier (recommended for launch) |
|---|---|---|---|
| Listing data and requests | under 100 MB in year one | Enough | Enough |
| Photos (500 listings) | about 1.2 GB | Free tier allows 1 GB, so it is tight | About 100 GB included on the Pro plan |
| Bandwidth | about 60 GB a month | Not enough at 10,000 visitors | Includes about 250 GB a month |

Free tiers are fine for testing. For a live site with ads, move to a paid plan so the site does not pause.

## 3. Monthly running costs

| Service | Purpose | Free option | Estimated paid cost | Notes |
|---|---|---|---|---|
| Database, login and photo storage | Listings, accounts, photos | Supabase free plan | about USD 25 a month (Pro plan) | Pauses when unused on the free plan |
| Website hosting and SSL | Public site | Netlify or Cloudflare Pages free plan | USD 0 to 20 a month | Free plan is enough for a basic site |
| Maps | Street map and location links | Free monthly credit on Google Maps Platform | USD 0 at small traffic | Check the current credit and terms |
| Email notifications | Alerts for requests and approvals | Resend free plan (about 3,000 emails a month) | about USD 20 a month if needed | Check current limits |
| Facebook automation | Auto-posting from listings | Make free plan | about USD 9 a month (paid plan) | Optional. Check operation limits |
| Domain name | Your web address | none | about USD 12 to 15 a year for a .com; .vn costs more | Register in your company or personal name |
| **Subtotal, launch (paid plans)** | | | **about USD 55 to 70 a month** | About 1.4 to 1.8 million VND |
| **Subtotal, testing (free plans)** | | | **about USD 0 to 2 a month** | Domain only |

## 4. Marketing budget

| Item | Estimate | Notes |
|---|---|---|
| Facebook and Instagram ads (test) | USD 5 to 10 a day (about USD 150 to 300 a month) | Start small, target expats in Da Nang, measure help requests per dollar |
| Ad creative | USD 0 if you use the post kit and Canva free | A designer costs extra if you want more |
| Search (SEO) | Mostly your time | Needs a public domain and regular listings |

## 5. One-time costs

| Item | Estimate | Notes |
|---|---|---|
| Website build (Phase 1) | Developer time, to be quoted | Public site, owner and broker areas, map, privacy policy |
| Legal review | To be quoted by a Vietnamese lawyer | Needed before taking any commission. Covers brokerage rules, personal data and listing terms |
| Company setup, if needed | To be quoted | Depends on how you register the business |
| Privacy policy and terms | Part of legal review | Required for collecting personal data |

## 6. Total budget scenarios (first 6 months)

| Scenario | Monthly | 6 months | In VND (approx.) |
|---|---|---|---|
| A. Testing only (current prototype) | USD 0 to 2 | USD 0 to 12 | under 0.5 million |
| B. Launch, lean (paid infrastructure, small ads) | USD 55 to 70 + ads USD 150 | USD 1,200 to 1,500 | about 31 to 39 million |
| C. Launch with active ads | USD 55 to 70 + ads USD 300 | USD 2,100 to 2,400 | about 55 to 62 million |

Add the one-time costs (development quote, legal review, company setup) on top. These are not included above because they depend on the quotes.

## 7. Where the money goes first

1. **Legal review** before any commission is charged. This protects the whole project.
2. **Public site build** so customers can find you.
3. **Small ad test** to learn which districts and property types get help requests.
4. **Infrastructure upgrade** only when the site has real traffic.

## 8. Cost controls

- Pause ads when cost per help request is above your target.
- Compress every photo before upload. The post kit already does this for social images.
- Check monthly usage on Supabase, Google Maps and Make.
- Keep one owner account for admin. Each extra user adds risk and cost to manage.
