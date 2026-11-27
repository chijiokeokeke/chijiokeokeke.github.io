# chijioke-okeke — personal site

Static site told as a story: a prologue, four chapters of software and architecture, then contact. Plain HTML + CSS, no build step required.

```
index.html       Prologue: headline + the four chapters
chapter-1..4     The story, 2009 to now. Each opens with an architecture diagram, then a build log
contact.html     Epilogue: email and LinkedIn
privacy.html     Privacy policy (website only for now)
me.jpg           Profile photo (240×240)
404.html, styles.css, favicon.svg, robots.txt, sitemap.xml, .nojekyll
build.py         Optional generator: edit content here, run `python3 build.py`, commit the output
```

---

## 1. Recommended free stack

| Layer | Pick | Why | Tradeoff |
|---|---|---|---|
| Hosting | **GitHub Pages**, user site (`<username>.github.io`) | Free, HTTPS by default, no cold starts, deploys on `git push`. A *user* site serves from the root of the domain, so `app-ads.txt` and Search Console verification files work if you ever need them. | 100 GB/month soft bandwidth cap (irrelevant here). Public repo on the free plan. |
| Framework | **Plain HTML/CSS** (this repo) | Nothing to build or break; loads instantly on mobile data; any reviewer bot can read it. | Editing content means editing HTML. Move to Astro later if you start blogging. |
| Domain | **`<username>.github.io`** now | $0, stable, Google-owned infra trusts it fine. | Less personal than a custom domain. |
| Upgrade path | `.com` or `.dev` (~$10–12/yr at Cloudflare Registrar, at cost) | Matches your brand; lets you use a domain email later. | Not free. Free "domains" (eu.org, is-a.dev) take days to approve and look less credible to reviewers. Avoid Freenom-style TLDs. |
| Email | Your existing Gmail | Already verified; works with `mailto:`. | If you buy a domain, add Cloudflare Email Routing (free) to forward `hello@yourdomain` to Gmail. |

**Alternatives:** Cloudflare Pages (`*.pages.dev`, also free, faster global CDN, private repos OK) or Netlify. Same files deploy unchanged on either.

---

## 2. Setup plan (about 30 minutes)

1. **Pick the GitHub username carefully.** The URL becomes `https://<username>.github.io`. Something like `chijiokeokeke` or `cokeke`. Create an account if needed.
2. **Create a repo named exactly `<username>.github.io`**, public, no template.
3. **Fill in the placeholders** (search the files for these):
   - `chijiokeokeke` → in `robots.txt` and `sitemap.xml`.
4. **Push:**
   ```bash
   cd site
   git init && git add . && git commit -m "Initial site"
   git branch -M main
   git remote add origin https://github.com/<username>/<username>.github.io.git
   git push -u origin main
   ```
5. **Turn on Pages:** repo → Settings → Pages → Source: *Deploy from a branch* → `main` / root. Tick **Enforce HTTPS**. Live in 1–2 minutes.
6. **Test on your phone**: home, menu, every link, `/privacy.html`, a broken URL (should show the 404 page), and tap the email link.
7. **Verify ownership in Google Search Console**: Add property → *URL prefix* → `https://<username>.github.io/` → HTML file method. Download the `google<hash>.html` file, add it to the repo root, push, click Verify. Use the **same Google account** as your Play Console.
8. **Paste URLs into Play Console** (see checklist).

---

## 3. Google Play Console checklist

**Account / developer profile**
- [ ] Developer name in Play Console is exactly `Chijioke Okeke` — same as the site header, footer, and "Developer name on Google Play" line. Mismatches are the most common reason for follow-up questions.
- [ ] Legal name and address in your payments profile match your ID document (the site does *not* need your street address or phone, and shouldn't show them).
- [ ] Contact email in Play Console = `cokeke01@gmail.com` (the one on the site), verified.
- [ ] Contact phone verified in Play Console.
- [ ] Website field: `https://<username>.github.io/` — required for organization accounts (must be verified via Search Console, step 7), optional but helpful for personal accounts.

**The website itself**
- [ ] Loads over HTTPS with no login, paywall, geo-block or cookie wall.
- [ ] Clearly identifies you: name, role, location (Lagos, Nigeria), and that you publish apps on Google Play.
- [ ] Working contact email visible on the page, not just in a form.
- [ ] Links to your Google Play developer page work (once you have one published app).
- [ ] No placeholder text ("App name", "Lorem ipsum", `YOUR_DEVELOPER_ID`).
- [ ] Mobile layout works; no horizontal scrolling.

**Privacy policy (per app)**
- [ ] Privacy policy URL: `https://<username>.github.io/privacy.html` (or `.../privacy.html#your-app` to deep-link).
- [ ] It's an HTML page, publicly reachable, not a PDF and not an editable Google Doc.
- [ ] It names you as the developer and gives a contact email.
- [ ] Each app's section matches what you declare in the **Data safety** form, exactly. Reviewers compare the two. If the app uses Firebase, AdMob, analytics or login, list them.
- [ ] If the app has accounts: a **data deletion** path is listed (in-app *and* a web method). Play Console asks for a deletion URL; you can use the privacy page anchor.
- [ ] Privacy policy link is also inside the app (settings/about screen).

**Release gotchas for new personal accounts**
- [ ] New personal developer accounts must run a **closed test with at least 12 testers for 14 continuous days** before applying for production access. Plan for this; the website doesn't shortcut it.
- [ ] Every app must be registered in Play Console for Android developer verification. Check the Play Console home page for any app awaiting registration.
- [ ] If you add ads later, put `app-ads.txt` in the repo root and set the website field to this domain.

---

## 4. Design direction

**Concept:** a career read like a repository's history, oldest commit first. Each chapter is a release (`v1 hello-hardware` … `v4 platforms`); each LinkedIn project is a commit in that chapter's build log. Each chapter opens with an architecture diagram of the kind of system built in that era, and the diagrams grow from a microcontroller to an API platform as the story goes on.

**Navigation:** a progress rail in the header shows where you are in the story; every page ends with a large "Next chapter" panel, so the site reads front to back.

**Palette:** editor `#15161C`, paper `#F6F7FB`, text `#1D2030`. One colour per chapter: orange `#FF9E64`, teal `#4FD1C5`, blue `#7AA2F7`, violet `#BB9AF7` (darker versions are used for text on light backgrounds).

**Type:** Schibsted Grotesk for headings and text; JetBrains Mono only for code-flavoured details (commit hashes, dates, version tags, diagram labels).

## When your first app goes live

Do this before you submit the app for review:
1. Add an Apps page back (or a section on the contact page) with the app name exactly as on Play, a store link, and your developer page link `https://play.google.com/store/apps/dev?id=...`.
2. Add an app section to `privacy.html`: what data the app collects, why, who it's shared with (e.g. Firebase), how long it's kept, and how to delete it. It must match your Play **Data safety** form.
3. Use `.../privacy.html` as the app's privacy policy URL in Play Console.

Until then, the site works for developer account verification as is: it identifies you, has a working email and a privacy policy.

## 5. Copy notes

- All copy comes from LinkedIn (headline, About, banner tagline, projects, skills, certifications). Nothing from the CV, except the email address used for contact.
- Commit hashes are generated from each project title; they're decorative.
- Chapter 4 entries are marked "Now" because LinkedIn doesn't date them.

## Updating

Edit the HTML (or `build.py` and run it), commit, push. GitHub Pages redeploys in about a minute.
