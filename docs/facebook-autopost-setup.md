# Facebook auto-posting: setup guide (free, official methods only)

## What is possible today, and what is not

- **The website cannot post to Facebook by itself.** Posting needs a Facebook Page access token and a server that calls Meta's Graph API. The website is not allowed to call outside services, and a token must never be placed in a public page.
- **The listing data is not reachable from outside.** Listings currently live inside the website's own database. Tools like Make or Zapier cannot read them, so they cannot "watch" your listings yet. This is solved in the platform migration (see the audit document).
- **Until then, use the Facebook post kit** (Owner panel > Manage listings > Facebook post). It makes the image and caption in about a minute per listing.

## Recommended free stack

| Need | Tool | Cost | Why |
|---|---|---|---|
| Watch new listings and post | **Make** (make.com) | Free plan with a monthly operations limit (check current limit on their pricing page) | Official Facebook Pages module, no code |
| Alternative | **n8n** (self-hosted) | Free, needs a small server | No operation limits, more setup |
| Source of listings | **Google Sheets** (interim) | Free | Make watches new rows; owner adds a row per listing |
| Designed post image | **Canva** (free) or the post kit | Free | Templates designed for Facebook posts |

Avoid free "auto-poster" apps that ask for your Facebook username and password. They break Facebook's rules and can take your Page down.

## Step 1: Create a Facebook developer app (one time)

1. Go to developers.facebook.com, log in with the account that manages your Page, and create an app. Choose the "Business" type.
2. Add the **Facebook Login** product (needed to generate tokens).
3. In the app settings, keep it in Development mode while you test. Posting to a Page you administer usually works without full review. Confirm the current permission rules in Meta's documentation before going live with many pages or users.

## Step 2: Get a long-lived Page access token

1. Open the Graph API Explorer (developers.facebook.com/tools/explorer), select your app.
2. Request these permissions: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`.
3. Generate a user token, then call `me/accounts` to find your Page and its Page access token.
4. Exchange it for a long-lived token using the Access Token Debugger. Note the Page ID.

Store the token only inside Make's connection settings. Never paste it into the website, a chat, or a shared document.

## Step 3: Connect Make to Facebook

1. Create a Make account (free).
2. Create a scenario: **Google Sheets > Watch Rows** (trigger) then **Facebook Pages > Create a Post** (action).
3. Map the columns: Message (caption), Photo URL (the designed image), Page ID.
4. Set the trigger to run every 15 minutes, and add a column "Posted" so each listing posts only once.

## Step 4: The designed image

- **Free and quick:** use the post kit in the website, download the image, and attach it.
- **Fully automatic:** Canva's free plan does not offer bulk generation. A paid service (for example Placid or Bannerbear) or a small server-side script can build the image from the sheet. Add this only once the platform has a backend.

## Safety checklist

- Turn on two-factor authentication for your Facebook and Make accounts.
- Give the Page only the roles you need. Do not share your admin login with anyone.
- Do not post photos you do not have rights to. Many listings in Da Nang are photographed by agents; ask permission or use your own photos.
- Avoid posting the same text repeatedly. Facebook reduces reach and can restrict Pages that look like spam. Vary the caption slightly and space posts out.
- Check each generated post once before it goes live, at least for the first few weeks.
- Keep the token secret and rotate it if you think it leaked.

## Testing order

1. Post one test listing to a private test Page or as a draft.
2. Check the image on desktop and mobile.
3. Enable the scenario for real listings.
4. Review Make's run history weekly for errors.

*Meta changes its developer rules and free-plan limits from time to time. Check the current pages linked above before you start.*
