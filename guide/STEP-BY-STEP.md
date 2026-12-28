# Step by step: put the code on GitHub and publish the demo

The pictures in this folder are schematic drawings. They show where things are, but GitHub's layout may look slightly different on your screen. The button names in **bold** are exact.

Before you start, unzip **DanangRentals.zip** so you have a folder named **DanangRentals**.

---

## Part A: Install two tools (one time only)

### A1. Install Git
1. Go to **git-scm.com**, click **Download**, and run the installer.
2. Press **Next** on every screen. You don't need to change anything.

### A2. Install GitHub CLI
1. Go to **cli.github.com** and download the version for your computer (Windows or Mac).
2. Run the installer and press **Next** until it finishes.

### A3. Open a terminal inside the DanangRentals folder
- **Windows:** open the DanangRentals folder in File Explorer, click the address bar at the top, type `cmd`, and press **Enter**. A black window opens already inside the folder.
- **Mac:** open the DanangRentals folder in Finder. Right-click the folder and choose **Services > New Terminal at Folder**. If that option is missing, open **Terminal** and type `cd ` (with a space), then drag the folder into the window and press **Enter**.

---

## Part B: Sign in to GitHub from the terminal (one time only)

In the terminal, type this and press **Enter**:

```
gh auth login
```

Answer the questions like this:
1. **Where do you use GitHub?** → choose **GitHub.com**
2. **Preferred protocol?** → choose **HTTPS**
3. **Authenticate Git with your GitHub credentials?** → **Yes**
4. **How would you like to authenticate?** → **Login with a web browser**

A code appears in the terminal. Press **Enter**. Your browser opens. Sign in to GitHub, paste the code, and click **Authorize**. Return to the terminal. It says you are logged in.

---

## Part C: Create the repository and upload the code

In the same terminal, type this and press **Enter**:

```
gh repo create DanangRentals --public --source=. --push
```

Wait about 30 seconds. The last lines should show the repository address.

Check it: open your browser and go to `https://github.com/YOUR-USERNAME/DanangRentals` (replace YOUR-USERNAME with your GitHub name). You should see the files: `site`, `app`, `docs`, `autopost`, and others.

**If you see "already exists":** the repository was created before. Skip to Part D.

---

## Part D: Turn on GitHub Pages (the public link)

### D1. Open the repository's Settings
![Find Settings](step1-repository-settings-tab.png)

1. On your repository page (`github.com/YOUR-USERNAME/DanangRentals`), find the row of tabs under the repository name: **Code, Issues, Pull requests, Actions, Projects, Security, Insights, Settings**.
2. Click **Settings**. It is the **last** tab on the right.
3. If you don't see it, zoom out your browser (**Ctrl** and **-** on Windows, **Cmd** and **-** on Mac), or click the **...** button at the end of the row.

**Important:** do not use your profile picture in the top-right corner. That opens your *account* settings, not the repository's settings.

### D2. Open the Pages section
![Pages source](step2-pages-source.png)

1. In the **left menu** of the Settings page, scroll to **Code and automation**.
2. Click **Pages**.

### D3. Choose GitHub Actions as the source
1. Under **Build and deployment**, find **Source**.
2. Click the dropdown (it may say **Deploy from a branch**).
3. Choose **GitHub Actions**.

Do not choose "Deploy from a branch". It cannot publish the `site` folder.

### D4. Wait for the first publish
1. Click the **Actions** tab on the repository (top row).
2. You will see a workflow named **Deploy demo to GitHub Pages**.
3. Wait until it shows a **green tick**. This takes about 1–2 minutes. A yellow dot means it is still running.
4. If it shows a **red cross**, click it and copy the error message to me.

### D5. Open your public link
Your link is:

```
https://YOUR-USERNAME.github.io/DanangRentals/
```

Open it in a **private window** to check it. You should see the sample listings and the footer.

---

## Part E: Update the site after a change

When you change a file later, open the terminal in the DanangRentals folder and type:

```
git add -A
git commit -m "describe what you changed"
git push
```

The site updates automatically after about 1–2 minutes.

---

## Part F: Use your own domain (optional, paid)

This is only needed if you want something like `danangrentals.com` instead of `github.io`.

1. Buy the domain from a registrar such as **Cloudflare Registrar** (about USD 10–12 a year). Check the price first.
2. Create a text file named `CNAME` (no extension) inside the `site` folder. Its only content is your domain, for example `danangrentals.com`.
3. In the terminal:
   ```
   git add -A
   git commit -m "add custom domain"
   git push
   ```
4. On GitHub, go to **Settings → Pages**. Under **Custom domain**, type your domain and click **Save**.
5. At your domain registrar, open the **DNS settings** and add these records:
   - **A** record, name `@`, pointing to each of `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (four records).
   - **CNAME** record, name `www`, pointing to `YOUR-USERNAME.github.io`.
   Check GitHub's current documentation for these addresses before saving.
6. Wait a few hours. Then tick **Enforce HTTPS** on the GitHub Pages settings page.

---

## Common problems

| Problem | What to do |
|---|---|
| `gh` is not recognised | Close the terminal and open a new one after installing GitHub CLI. |
| I can't find Settings | Use the repository's tab row, not your profile picture. Zoom out if the tab is hidden. |
| Actions shows a red cross | Click it, copy the message, and send it to me. |
| The link shows "404" | Wait 5 minutes, then check that Source is **GitHub Actions** and the workflow is green. |
| The site shows an old version | Press **Ctrl+Shift+R** (Windows) or **Cmd+Shift+R** (Mac). |
| It asks for a password on push | Use a personal access token from GitHub settings, not your account password. Never paste it into a file or a chat. |

## Reminder

- The repository must be **public** for free GitHub Pages. The code will be visible to anyone. It contains no passwords or personal data.
- Share the **public demo link** with anyone. Share the **Claude app link** only with invited testers.
