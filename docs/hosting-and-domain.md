# Hosting and domain: how to get a public link

## Short answer

1. **Now (free, today):** publish the **demo** from `site/` on **GitHub Pages**. It gives a public link with sample listings. Visitors can browse and try the owner panel; nothing is saved between visits.
2. **Test with friends (free, works today):** keep using the Claude link from the app. Share it from Claude with Contributor access.
3. **Real public site (Phase 1):** a free domain name on **Cloudflare Pages**, with **Supabase** (free tier) for the database, sign-in and photos.

## 1. Free hosting for a public link

| Option | Free allowance | Good for | Limits | Verdict |
|---|---|---|---|---|
| **GitHub Pages** | Unlimited static hosting from a public repository | The demo now; you already use GitHub | Public repository only on the free plan; no server code | **Use now for the demo** |
| **Cloudflare Pages** | Unlimited bandwidth for static sites; free SSL | Phase 1 public site with your own domain | Build limits; needs a Cloudflare account | **Use for Phase 1** |
| Netlify | About 100 GB bandwidth a month on the free plan | Alternative to Cloudflare | Bandwidth limit; account needed | Good backup |
| Vercel | Free hobby plan | Developers building Next.js | Hobby plan is for non-commercial use | Not for a business site |

Recommended path: GitHub Pages for the demo, then Cloudflare Pages when you buy a domain.

## 2. Domain name

| Option | Approx. cost | Notes |
|---|---|---|
| `yourname.github.io` | Free | Good for testing. It is not a branded address. |
| **.com via Cloudflare Registrar** | About USD 10 to 12 a year at cost | No markup on renewals; DNS and SSL included. Check the current price on the Cloudflare site. |
| .com via Namecheap or similar | About USD 10 to 15 the first year | Renewal prices are usually higher. |
| .vn | Varies; needs a Vietnamese accredited registrar | Vietnamese domains have registration rules. Check with a local registrar and a lawyer if you want .vn. |

Prices change. Check each provider before buying.

Suggested name: choose a short name that people can remember and type, such as `danangrentals` plus a suffix you can get (`.com`, `.app`, or `.vn`). Check trademarks and availability first.

## 3. Step by step: GitHub Pages demo (free, about 15 minutes)

1. Push the repository to GitHub (see section 5).
2. In the repository, open **Settings > Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**. (The workflow in `.github/workflows/pages.yml` publishes the `site/` folder. GitHub's "deploy from branch" option cannot select `/site`.)
4. After about a minute, the public link appears: `https://YOUR-USERNAME.github.io/DanangRentals/`.
5. Open it in a private window and check that listings, the map and the footer appear.

Before you make the repository public, check that it contains no personal data, tokens or recovered test records. The `recovery/` folder is not part of the repository on purpose.

## 4. Step by step: real public site (Phase 1, later)

1. Buy the domain on Cloudflare Registrar.
2. Create a Supabase project (free tier). Move the database, sign-in and photos there, with access rules.
3. Connect the GitHub repository to Cloudflare Pages. Set the build output to the folder with the site.
4. Point the domain to Cloudflare Pages.
5. Before going public, complete the high-priority items in `docs/audit-v2.md`: server-side enforcement of hidden and banned content, anonymous reporting with limits, the takedown procedure, a privacy policy and terms.

## 5. Put the project on GitHub

The GitHub connection is not available to me from this conversation, so the push has to be run on your computer. Use one of these options.

**Option A: GitHub CLI (simplest)**
```bash
# one time: install GitHub CLI from cli.github.com, then sign in
gh auth login
# inside the DanangRentals folder
gh repo create DanangRentals --public --source=. --push
```

**Option B: plain git**
1. On github.com, create an empty repository named `DanangRentals`.
2. In the `DanangRentals` folder:
```bash
git remote add origin https://github.com/YOUR-USERNAME/DanangRentals.git
git push -u origin main
```
Sign in with a personal access token (create one in GitHub settings, limited to this repository). Do not paste it into chat or into a file in the repository.

## 6. Before you share a public link

- Share only the demo link publicly. The Claude link is for invited testers.
- The demo shows sample data only. Do not put real phone numbers or addresses in it.
- Tell visitors the site is a test. Do not ask them to pay deposits or share bank details.
- Remember that the public repository exposes the code. Never commit tokens, passwords or personal data.
