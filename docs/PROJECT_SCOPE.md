# Project Scope — Etsuko Website v1

**Project name:** `Etsuko_Website_v1`  
**Repository:** [github.com/etsukagoshi-netizen/Etsuko_Website_v1](https://github.com/etsukagoshi-netizen/Etsuko_Website_v1) (public)  
**Local path:** `~/Projects/etsukotsukagoshi-website`  
**Target domain (later):** `etsukotsukagoshi.com` on Cloudflare  
**Hosting (planned):** Cloudflare Pages (free tier)  
**Legacy site:** [http://etsuko.info](http://etsuko.info) (WordPress, PHP 5.6)

---

## Goal

Rebuild Etsuko Tsukagoshi’s personal/professional site (**ラブ＆マリッジ研究所**) as a **static website** that:

- Looks and reads like the current etsuko.info design
- Keeps all important Japanese content and navigation
- Can be edited locally in Cursor
- Deploys automatically from GitHub to Cloudflare Pages
- Eventually serves on `etsukotsukagoshi.com` (domain purchase deferred)

---

## Site map (v1)

| Route | File | Status |
|-------|------|--------|
| TOP | `index.html` | Built — slider, news, content tiles, blog preview |
| PROFILE | `profile.html` | Built |
| SERVICE | `service.html` | Built |
| EVENT | `event.html` | Built — outdated date removed; LINE@ for schedule |
| BLOG (list) | `blog/index.html` | Built — titles/dates; bodies pending |
| CONTACT | `contact.html` | Built — Formspree placeholder |
| WRITING | `writing.html` | Built |
| SPEAKING | `speaking.html` | Built — stub; expand from legacy if needed |
| COMMUNITY | `community.html` | Built — stub |
| LINE@ | `line.html` | Built — needs LINE URL |
| BOOKS | `books.html` | Built |
| Blog posts | `blog/*.html` | **Done** — 112 posts migrated from etsuko.info |

---

## Phased delivery

### Phase 0 — Foundation ✅ (current)

- [x] Local project folder and structure
- [x] Shared CSS/JS matching legacy theme
- [x] Core static pages
- [x] Hero images downloaded from legacy site
- [x] Engineering culture + scope docs (this file)
- [x] Xcode CLT / git / Python available locally

### Phase 1 — Local dev + GitHub (in progress)

- [ ] Git init and first commit
- [ ] Public GitHub repo `Etsuko_Website_v1`
- [ ] Push `main` branch
- [ ] Localhost preview verified (`python3 -m http.server 8000`)

### Phase 2 — Content migration

- [x] Full blog post bodies (verbatim Japanese) from etsuko.info archives — 112 posts
- [x] Blog images at full WordPress upload resolution (`images/posts/`)
- [x] Hero/profile images at full resolution
- [ ] SPEAKING / COMMUNITY / LINE@ pages filled from legacy where missing
- [ ] Formspree account + replace `YOUR_FORM_ID` in `contact.html`
- [ ] LINE@ official URL on `line.html`

### Phase 3 — Cloudflare Pages

- [ ] Cloudflare account + connect GitHub repo
- [ ] Pages project: no build command, output directory `/`
- [ ] Verify `*.pages.dev` preview URL

### Phase 4 — Domain (deferred)

- [ ] Register `etsukotsukagoshi.com` on Cloudflare (~$10/year)
- [ ] Attach custom domain to Pages project
- [ ] Optional: redirect `etsuko.info` → new domain

---

## Content policy

- **Retain Japanese** for all user-visible text unless Etsuko requests updates.
- **Update intentionally** where legacy is wrong or stale (e.g. old EVENT dates, “日本生活ただいま4年”).
- **External links** (Facebook, Twitter, Instagram, DRESS) stay as on the legacy site unless told otherwise.

---

## Technical constraints

| Requirement | Choice |
|-------------|--------|
| Hosting | Cloudflare Pages (static only) |
| Build step | None for v1 |
| Dependencies | None (no Node/npm required) |
| Contact form | Client-side POST to Formspree (or mailto fallback) |
| Blog | Static HTML files under `blog/` |

---

## Cost estimate (when domain is added)

| Item | Annual cost |
|------|-------------|
| Domain `.com` on Cloudflare | ~$10 |
| Cloudflare Pages | $0 |
| Formspree (low volume) | $0 |

---

## Success criteria for v1

1. Site runs locally at `http://localhost:8000` with working navigation and styling.
2. Code lives in public GitHub repo `Etsuko_Website_v1`.
3. Cloudflare Pages serves the same site from Git (domain optional for “v1 done”).
4. Main pages match legacy structure; blog migration can continue after launch.

---

## References

- Legacy site: http://etsuko.info (HTTP; HTTPS currently broken)
- Original WordPress theme: `new-standard-2`
- Deployment notes: `README.md` in repo root
