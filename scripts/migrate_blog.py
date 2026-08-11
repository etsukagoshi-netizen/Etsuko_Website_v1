#!/usr/bin/env python3
"""One-time migration: etsuko.info blog archives -> static HTML."""

import html
import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
BLOG_DIR = ROOT / "blog"
IMG_DIR = ROOT / "images" / "posts"
BASE = "http://etsuko.info"

# Homepage / index slugs already in use
SLUG_MAP = {
    867: "the-daily-stoic",
    859: "she-rensai-4",
    853: "hito-wo-miru-me",
    841: "joan-halifax",
    834: "halloween",
    828: "line-testimonial",
    822: "world-mental-health-day",
    816: "fukou-no-honshitsu",
    812: "she-rensai-3",
    805: "watashi-toha-nanika",
    800: "ruizuruen-shindan",
    797: "remembering-911",
}

HEADER = """  <header class="site-header">
    <div class="header-inner">
      <a href="/" class="site-logo">ラブ＆マリッジ研究所</a>
      <nav class="main-nav" aria-label="メインナビゲーション">
        <ul>
          <li><a href="/">TOP</a></li>
          <li><a href="/profile.html">PROFILE</a></li>
          <li><a href="/service.html">SERVICE</a></li>
          <li><a href="/event.html">EVENT</a></li>
          <li><a href="/blog/">BLOG</a></li>
          <li><a href="/contact.html">CONTACT</a></li>
          <li class="social-nav"><a href="https://www.facebook.com/etsuko" target="_blank" rel="noopener">Facebook</a></li>
          <li class="social-nav"><a href="https://twitter.com/EtsukoT" target="_blank" rel="noopener">Twitter</a></li>
          <li class="social-nav"><a href="https://www.instagram.com/etsukagoshi/" target="_blank" rel="noopener">Instagram</a></li>
        </ul>
      </nav>
    </div>
  </header>"""


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "EtsukoWebsiteMigration/1.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return resp.read().decode("utf-8", errors="replace")


def collect_archive_urls() -> list[str]:
    urls = []
    seen = set()
    for page in range(1, 20):
        page_url = f"{BASE}/blog/" if page == 1 else f"{BASE}/blog/page/{page}/"
        try:
            doc = fetch(page_url)
        except Exception:
            break
        found = re.findall(r'href="(http://etsuko\.info/archives/(\d+))"', doc)
        if not found:
            break
        for full, _pid in found:
            if full not in seen:
                seen.add(full)
                urls.append(full)
    return urls


def best_image_url(img_tag: str) -> Optional[str]:
    srcset = re.search(r'srcset="([^"]+)"', img_tag)
    if srcset:
        candidates = []
        for part in srcset.group(1).split(","):
            part = part.strip()
            if not part:
                continue
            bits = part.split()
            url = bits[0]
            w = 0
            if len(bits) > 1 and bits[1].endswith("w"):
                try:
                    w = int(bits[1][:-1])
                except ValueError:
                    pass
            candidates.append((w, url))
        if candidates:
            return max(candidates, key=lambda x: x[0])[1]
    src = re.search(r'src="([^"]+)"', img_tag)
    return src.group(1) if src else None


def full_size_url(url: str) -> str:
    """Prefer original upload without WordPress resize suffix."""
    if not url or "etsuko.info/wp-content" not in url:
        return url
    # strip -300x225 before extension
    return re.sub(r"-\d+x\d+(?=\.\w+$)", "", url)


def local_image(url: str, post_id: int, cache: dict) -> str:
    if not url or url.startswith("data:"):
        return url
    if "etsuko.info/wp-content" not in url and "etsuko.info" not in url:
        return url
    url = full_size_url(url)
    if url in cache:
        return cache[url]
    path = urllib.parse.urlparse(url).path
    name = os.path.basename(path)
    name = re.sub(r"[^\w.\-]", "_", name)
    local_name = f"{post_id}-{name}"
    dest = IMG_DIR / local_name
    if not dest.exists():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "EtsukoWebsiteMigration/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                dest.write_bytes(resp.read())
        except Exception as exc:
            print(f"  img fail {url}: {exc}")
            return url
    web_path = f"/images/posts/{local_name}"
    cache[url] = web_path
    return web_path


def rewrite_content_images(content: str, post_id: int, cache: dict) -> str:
    def repl_img(match):
        tag = match.group(0)
        url = best_image_url(tag)
        if not url:
            return tag
        local = local_image(url, post_id, cache)
        # rebuild simple img tag
        alt_m = re.search(r'alt="([^"]*)"', tag)
        alt = alt_m.group(1) if alt_m else ""
        cls_m = re.search(r'class="([^"]*)"', tag)
        cls = cls_m.group(1) if cls_m else ""
        class_attr = f' class="{cls}"' if cls else ""
        return f'<img src="{local}" alt="{html.escape(alt)}" loading="lazy"{class_attr}>'

    content = re.sub(r"<img[^>]+>", repl_img, content)
    # remove scripts, iframes, share widgets
    content = re.sub(r"<script[\s\S]*?</script>", "", content, flags=re.I)
    content = re.sub(r"<iframe[\s\S]*?</iframe>", "", content, flags=re.I)
    # fix internal links to archives -> local blog files
    def repl_link(m):
        href = m.group(1)
        mm = re.search(r"/archives/(\d+)", href)
        if mm:
            pid = int(mm.group(1))
            slug = SLUG_MAP.get(pid, str(pid))
            return f'href="/blog/{slug}.html"'
        if href.startswith(BASE):
            path = href[len(BASE) :]
            if path in ("", "/"):
                return 'href="/"'
            return f'href="{path}"'
        return m.group(0)

    content = re.sub(r'href="(http://etsuko\.info[^"]*)"', repl_link, content)
    content = re.sub(r'href="(/[^"]*)"', lambda m: f'href="{m.group(1)}"', content)
    return content.strip()


def parse_post(url: str) -> Optional[dict]:
    post_id = int(url.rstrip("/").split("/")[-1])
    doc = fetch(url)
    article = re.search(r"<article[^>]*>([\s\S]*?)</article>", doc)
    if not article:
        return None
    block = article.group(1)

    title_m = re.search(r'<h2 class="title"[^>]*>([\s\S]*?)</h2>', block)
    title = re.sub(r"<[^>]+>", "", title_m.group(1)).strip() if title_m else "Untitled"

    date_m = re.search(r'itemprop="datePublished">([^<]+)<', block)
    date = date_m.group(1).strip() if date_m else ""

    cats = [
        re.sub(r"<[^>]+>", "", c).strip()
        for c in re.findall(
            r'<ul class="category"[^>]*>([\s\S]*?)</ul>', block
        )
    ]
    categories = []
    if cats:
        categories = [
            re.sub(r"<[^>]+>", "", x).strip()
            for x in re.findall(r"<li[^>]*>([\s\S]*?)</li>", cats[0])
        ]

    tags = []
    tag_block = re.search(r'<ul class="tag"[^>]*>([\s\S]*?)</ul>', block)
    if tag_block:
        tags = [
            re.sub(r"<[^>]+>", "", x).strip()
            for x in re.findall(r"<li[^>]*>([\s\S]*?)</li>", tag_block.group(1))
        ]

    eyecatch = None
    meta_img = re.search(r'itemprop="image" content="([^"]+)"', block)
    if meta_img:
        eyecatch = meta_img.group(1)

    content_m = re.search(
        r'<div class="content post-content post-content-main post-content-post">([\s\S]*?)</div>',
        block,
    )
    body_html = content_m.group(1).strip() if content_m else ""

    return {
        "id": post_id,
        "url": url,
        "title": title,
        "date": date,
        "categories": categories,
        "tags": tags,
        "eyecatch": eyecatch,
        "body_html": body_html,
    }


def render_post(post: dict, body_html: str) -> str:
    slug = SLUG_MAP.get(post["id"], str(post["id"]))
    tags_html = "".join(f"<span>{html.escape(t)}</span>" for t in post["categories"] + post["tags"])
    title_esc = html.escape(post["title"])
    date_esc = html.escape(post["date"])
    breadcrumb = f'<nav class="breadcrumb"><a href="/">TOP</a> &gt; <a href="/blog/">Blog</a> &gt; {title_esc}</nav>'

    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_esc} | ラブ＆マリッジ研究所</title>
  <link rel="stylesheet" href="/css/style.css">
</head>
<body>
{HEADER}

  <main class="page-main">
    <div class="container page-layout">
      <article class="page-content">
        {breadcrumb}
        <header class="post-header">
          <h1>{title_esc}</h1>
          <div class="post-meta">{date_esc}</div>
          <div class="post-tags">{tags_html}</div>
        </header>
        <div class="post-body">
{body_html}
        </div>
        <p class="more-link"><a href="/blog/">← 記事一覧へ</a></p>
      </article>
      <aside class="sidebar">
        <div class="sidebar-section">
          <h2>最近の投稿</h2>
          <ul class="sidebar-links" id="recent-posts">
            <li><a href="/blog/">記事一覧へ</a></li>
          </ul>
        </div>
      </aside>
    </div>
  </main>
</body>
</html>
"""


def render_index(posts: list[dict]) -> str:
    items = []
    for p in posts:
        slug = SLUG_MAP.get(p["id"], str(p["id"]))
        title = html.escape(p["title"])
        date = html.escape(p["date"])
        items.append(
            f'        <li class="blog-item"><a href="/blog/{slug}.html"><div class="blog-meta">{date}</div><h3>{title}</h3></a></li>'
        )
    listing = "\n".join(items)
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>BLOG | ラブ＆マリッジ研究所</title>
  <link rel="stylesheet" href="/css/style.css">
</head>
<body>
{HEADER}

  <main class="page-main">
    <div class="container">
      <nav class="breadcrumb"><a href="/">TOP</a> &gt; BLOG</nav>
      <h2 class="section-title">BLOG</h2>
      <ul class="blog-list">
{listing}
      </ul>
      <p style="margin-top:2rem;color:#666;font-size:0.9375rem;">{len(posts)}件の記事を移行済み（etsuko.info より）</p>
    </div>
  </main>
</body>
</html>
"""


def main():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    urls = collect_archive_urls()
    print(f"Found {len(urls)} posts")

    posts = []
    img_cache = {}

    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] {url}")
        try:
            post = parse_post(url)
        except Exception as exc:
            print(f"  FAIL parse: {exc}")
            continue
        if not post or not post["body_html"]:
            print("  SKIP empty body")
            continue

        body = rewrite_content_images(post["body_html"], post["id"], img_cache)
        if post["eyecatch"]:
            local_eye = local_image(post["eyecatch"], post["id"], img_cache)
            if not body.lstrip().startswith("<"):
                pass
            # prepend eyecatch if not already in body as first img
            if local_eye not in body:
                body = f'<p><img src="{local_eye}" alt="" class="post-eyecatch"></p>\n' + body

        slug = SLUG_MAP.get(post["id"], str(post["id"]))
        out = BLOG_DIR / f"{slug}.html"
        out.write_text(render_post(post, body), encoding="utf-8")
        posts.append(post)
        time.sleep(0.15)

    posts.sort(key=lambda p: p["id"], reverse=True)
    (BLOG_DIR / "index.html").write_text(render_index(posts), encoding="utf-8")
    (ROOT / "blog" / "manifest.json").write_text(
        json.dumps(
            [
                {
                    "id": p["id"],
                    "slug": SLUG_MAP.get(p["id"], str(p["id"])),
                    "title": p["title"],
                    "date": p["date"],
                }
                for p in posts
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Done: {len(posts)} posts, {len(img_cache)} images")


if __name__ == "__main__":
    main()
