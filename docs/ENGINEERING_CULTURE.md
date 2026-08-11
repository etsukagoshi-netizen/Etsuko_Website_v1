# Engineering Culture — Etsuko Website v1

This document defines how we build and maintain this project. It is written for humans and for AI assistants working in Cursor.

## Principles

1. **Static first** — The site is plain HTML, CSS, and minimal JavaScript. No WordPress, no PHP, no database. Simple to host on Cloudflare Pages and simple to reason about.

2. **Minimal scope** — Change only what the task requires. Prefer small, focused edits over large refactors.

3. **Match the original design** — Visual and structural fidelity to [etsuko.info](http://etsuko.info) unless Etsuko explicitly asks to update content or layout.

4. **Japanese content, English workflow** — All public-facing copy stays in Japanese. Planning, commits, and assistant conversation happen in English unless Etsuko prefers otherwise.

5. **Local before deploy** — Preview on `localhost` before pushing. Every push to `main` can auto-deploy to Cloudflare Pages once connected.

6. **No secrets in the repo** — API keys (e.g. Formspree), tokens, and credentials live in environment or dashboard settings, not in committed files.

## Repository conventions

| Area | Convention |
|------|------------|
| Pages | One HTML file per route at repo root or under `blog/` |
| Styles | Shared `css/style.css`; avoid inline styles except where unavoidable |
| Scripts | `js/` for small, dependency-free behavior (e.g. hero slider) |
| Images | `images/`; prefer local assets over hotlinking to etsuko.info |
| Docs | `docs/` for project context (this file, scope, deployment notes) |
| Commits | Clear English messages describing *why*, not just *what* |

## Quality bar

- Pages must be readable on mobile (responsive layout in `style.css`).
- Links should work relative to site root (`/path`) for Cloudflare Pages.
- Preserve semantic HTML (`header`, `main`, `nav`, `article`) for accessibility.
- When migrating blog posts, copy **verbatim** Japanese text from the source unless Etsuko requests edits.

## Deployment culture

- **GitHub** = source of truth (code history, collaboration).
- **Cloudflare Pages** = hosting (build from `main`, no build step for v1).
- **Domain** (`etsukotsukagoshi.com`) = purchased and attached later on Cloudflare Registrar.
- Do not force-push `main`. Do not commit unless Etsuko asks or the task explicitly includes it.

## How assistants should work

1. Read `docs/PROJECT_SCOPE.md` before large changes.
2. Edit files in this repo; do not scatter copies under `~/`.
3. After substantive changes, remind Etsuko how to preview locally if the server is not running.
4. Flag outdated content (dates, EVENT copy) rather than silently copying stale text.

## Out of scope for v1

- CMS, admin panel, or WordPress compatibility
- Server-side contact form (use Formspree or similar)
- Full blog archive migration in one pass (phased import)
- Email hosting at the custom domain
- Analytics beyond what Cloudflare provides for free (optional later)
