# etsukotsukagoshi.com — ラブ＆マリッジ研究所

Static rebuild of [etsuko.info](http://etsuko.info) for **etsukotsukagoshi.com** on Cloudflare Pages.

## Local preview

```bash
cd ~/Projects/etsukotsukagoshi-website
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000)

## Project structure

```
index.html          TOP (home)
profile.html        PROFILE
service.html        SERVICE
event.html          EVENT
contact.html        CONTACT (+ Formspree form)
writing.html        WRITING
speaking.html       SPEAKING
community.html      COMMUNITY
line.html           LINE@
books.html          BOOKS
blog/               Blog listing + posts (in progress)
css/style.css       Shared styles
js/slider.js        Hero image slider
images/             Site images
```

## Deployment plan (Cloudflare Pages)

### Phase 1 — Install git (one-time)

```bash
xcode-select --install
```

### Phase 2 — Buy domain on Cloudflare

1. Sign up at [cloudflare.com](https://dash.cloudflare.com/sign-up)
2. **Domain Registration** → search `etsukotsukagoshi.com` → register (~$10/year)
3. Domain, DNS, and SSL are managed in the same dashboard

### Phase 3 — Push code to GitHub

1. Create a **public** repo on GitHub (e.g. `etsukotsukagoshi-website`)
2. From this folder:

```bash
cd ~/Projects/etsukotsukagoshi-website
git init
git add .
git commit -m "Initial static site for etsukotsukagoshi.com"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/etsukotsukagoshi-website.git
git push -u origin main
```

### Phase 4 — Connect Cloudflare Pages

1. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**
2. Select your GitHub repo
3. Build settings:
   - **Framework preset:** None
   - **Build command:** (leave empty)
   - **Build output directory:** `/` (root)
4. Deploy → site live at `*.pages.dev`

### Phase 5 — Custom domain

1. Pages project → **Custom domains** → add `etsukotsukagoshi.com` and `www.etsukotsukagoshi.com`
2. Cloudflare auto-configures DNS (domain already on Cloudflare)
3. SSL is automatic (free)

### Phase 6 — Contact form

1. Sign up at [formspree.io](https://formspree.io) (free tier)
2. Create a form → copy form ID
3. Replace `YOUR_FORM_ID` in `contact.html`

## Costs (annual)

| Item | Cost |
|------|------|
| Domain `etsukotsukagoshi.com` | ~$10/year |
| Cloudflare Pages hosting | $0 |
| SSL, CDN, bandwidth | $0 |
| Formspree (contact form) | $0 (free tier) |

**Total: ~$10/year**

## Still to do

- [ ] Migrate full blog post bodies from etsuko.info
- [ ] Add LINE@ URL on `line.html`
- [ ] Set up Formspree for contact form
- [ ] Install Xcode CLT + push to GitHub
- [ ] Connect Cloudflare Pages
- [ ] Optional: redirect etsuko.info → etsukotsukagoshi.com

## Editing content

- All page text is in plain `.html` files
- Shared styles: `css/style.css`
- We edit in English; site content stays in Japanese
