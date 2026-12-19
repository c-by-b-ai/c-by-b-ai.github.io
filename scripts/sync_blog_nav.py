#!/usr/bin/env python3
"""Synchronize the c-by-b.ai multi-thread static HTML site.

Reads:
    site/threads.json  (major research threads shown as cards on site/index.html)
    site/posts.json    (ordered oldest -> newest within each thread, tagged with "thread")

Generates / updates:
    site/index.html                          (program home: 3 thread cards + 5 most recent notes)
    site/threads/<slug>/index.html           (dedicated home page per thread + optional overview)
    site/posts/<slug>/index.html             (per-thread prev/next nav between markers)

Usage:
    python3 scripts/sync_blog_nav.py
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
THREADS_JSON = SITE_DIR / "threads.json"
POSTS_JSON = SITE_DIR / "posts.json"
INDEX_HTML = SITE_DIR / "index.html"
CSS_VERSION = "4"
RECENT_LIMIT = 5

NAV_PATTERN = re.compile(
    r"<!-- POST_NAV_START -->.*?<!-- POST_NAV_END -->",
    flags=re.DOTALL,
)


def render_head_extras(prefix: str) -> str:
    return (
        f'  <link rel="icon" type="image/png" href="{prefix}gallery/favicons/favicon.png">\n'
        f'  <link rel="stylesheet" href="{prefix}assets/blog.css?v={CSS_VERSION}">\n'
        '  <script defer data-domain="c-by-b.ai" src="https://plausible.io/js/script.js"></script>'
    )


def render_header(threads: list[dict], prefix: str) -> str:
    links = [f'<a href="{prefix}index.html">Home</a>']
    for t in threads:
        links.append(
            f'<a href="{prefix}{html.escape(t["path"])}index.html">{html.escape(t["short_title"])}</a>'
        )
    links.append('<a href="https://github.com/c-by-b-ai">GitHub</a>')
    nav_inner = "\n        ".join(links)
    return f"""  <header class="site-header">
    <div class="site-header-inner">
      <a class="site-brand" href="{prefix}index.html"><img class="site-brand-logo" src="{prefix}gallery/logo-medium.png" alt="">c-by-b<span>.ai</span></a>
      <nav class="site-nav" aria-label="Site navigation">
        {nav_inner}
      </nav>
    </div>
  </header>"""


def render_footer() -> str:
    return """  <footer class="site-footer">
    <span>Nathan Meyer &middot; c-by-b.ai &mdash; Constraint-by-Balance &middot; <a href="mailto:contact@constraint-by-balance.ai">contact@c-by-b.ai</a></span>
    <span>Static HTML &middot; No personal data collected &middot; Paper 1 v1: <a href="https://doi.org/10.5281/zenodo.21817461">doi:10.5281/zenodo.21817461</a></span>
  </footer>"""


def render_post_card(post: dict, prefix: str, thread_title: str | None = None) -> str:
    href = f'{prefix}{html.escape(post["path"])}index.html'
    pill_text = thread_title if thread_title else post["series"]
    return "\n".join([
        '      <li class="post-card">',
        '        <div class="post-card-meta">',
        f'          <span class="series-pill">{html.escape(pill_text)}</span>',
        f'          <time datetime="{html.escape(post["date"])}">{html.escape(post["date"])}</time>',
        f'          <span>{html.escape(post["reading_time"])}</span>',
        "        </div>",
        f'        <h2><a href="{href}">{html.escape(post["title"])}</a></h2>',
        f'        <p>{html.escape(post["summary"])}</p>',
        "      </li>",
    ])


def render_program_home(threads: list[dict], posts: list[dict]) -> str:
    thread_by_slug = {t["slug"]: t for t in threads}
    counts: dict[str, int] = {t["slug"]: 0 for t in threads}
    for p in posts:
        if p["thread"] in counts:
            counts[p["thread"]] += 1

    card_blocks: list[str] = []
    for t in threads:
        n = counts.get(t["slug"], 0)
        if n > 0:
            pill = f"{n} note" if n == 1 else f"{n} notes"
        else:
            pill = t["status"]
        href = f'{html.escape(t["path"])}index.html'
        accent = html.escape(t["accent"])
        card_blocks.append(
            "\n".join([
                f'      <a class="thread-card accent-{accent}" href="{href}">',
                '        <div class="thread-meta">',
                f'          <span class="thread-pill">{html.escape(pill)}</span>',
                "        </div>",
                f'        <h2>{html.escape(t["title"])}</h2>',
                f'        <p>{html.escape(t["tagline"])}</p>',
                '        <span class="thread-cta">Explore thread &rarr;</span>',
                "      </a>",
            ])
        )
    cards_html = "\n".join(card_blocks)

    recent_posts = sorted(posts, key=lambda p: p["date"], reverse=True)[:RECENT_LIMIT]
    recent_items = "\n".join(
        render_post_card(p, "", thread_by_slug[p["thread"]]["short_title"])
        for p in recent_posts
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>c-by-b.ai — Constraint-by-Balance Research</title>
  <meta name="description" content="Independent research under the Constraint-by-Balance theme: agent control architectures, Concept Spectroscopy, and The Cube.">
{render_head_extras("")}
</head>
<body>
{render_header(threads, "")}

  <main class="home-main">
    <section class="home-hero">
      <p class="eyebrow">Constraint-by-Balance</p>
      <h1>c-by-b.ai Research Notes</h1>
      <p>Independent research exploring how constraints shape capability, alignment, and control &mdash; across autonomous agent architectures and the internal geometry of language models.</p>
    </section>

    <section aria-label="Research threads">
      <div class="thread-grid">
{cards_html}
      </div>
    </section>

    <section class="latest-section" aria-label="Recent notes">
      <p class="section-label">Recent Notes (Latest {len(recent_posts)} of {len(posts)})</p>
      <ul class="post-list">
{recent_items}
      </ul>
    </section>
  </main>

{render_footer()}
</body>
</html>
"""


def render_thread_home(threads: list[dict], thread: dict, thread_posts: list[dict]) -> str:
    prefix = "../../"
    accent = html.escape(thread["accent"])

    overview_html = ""
    frag_rel = thread.get("overview_fragment")
    if frag_rel:
        frag_path = SITE_DIR / frag_rel
        if frag_path.exists():
            overview_html = frag_path.read_text(encoding="utf-8").rstrip() + "\n\n"

    if thread_posts:
        list_html = "\n".join(
            render_post_card(p, prefix, p["series"]) for p in thread_posts
        )
        content_html = f"""    <section aria-label="Notes in this thread">
      <p class="section-label">Notes in this thread ({len(thread_posts)}, reading order)</p>
      <ul class="post-list">
{list_html}
      </ul>
    </section>"""
    else:
        empty_msg = (
            "Write-ups for this thread are forthcoming. In the meantime, the Concept "
            "Spectroscopy notes cover the work that motivated building a wider observatory."
        )
        content_html = f"""    <section class="empty-thread" aria-label="Thread status">
      <p><strong>{html.escape(thread["status"])}</strong></p>
      <p>{html.escape(empty_msg)}</p>
      <p><a href="../../index.html">&larr; Back to all research threads</a></p>
    </section>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(thread["title"])} — c-by-b.ai</title>
  <meta name="description" content="{html.escape(thread["tagline"])}">
{render_head_extras(prefix)}
</head>
<body>
{render_header(threads, prefix)}

  <main class="index-main">
    <a class="thread-breadcrumb" href="../../index.html">&larr; All research threads</a>
    <section class="index-hero">
      <span class="thread-accent-bar accent-{accent}" aria-hidden="true"></span>
      <h1>{html.escape(thread["title"])}</h1>
      <p>{html.escape(thread["intro"])}</p>
    </section>

{overview_html}{content_html}
  </main>

{render_footer()}
</body>
</html>
"""


def render_nav_block(thread: dict, thread_posts: list[dict], idx: int) -> str:
    prev_post = thread_posts[idx - 1] if idx > 0 else None
    next_post = thread_posts[idx + 1] if idx + 1 < len(thread_posts) else None

    if prev_post:
        prev_html = (
            f'<a class="post-nav-link prev" href="../../{html.escape(prev_post["path"])}index.html">'
            f'<span class="post-nav-dir">&larr; Previous</span>'
            f'<span class="post-nav-title">{html.escape(prev_post["title"])}</span>'
            f"</a>"
        )
    else:
        prev_html = f'<span class="post-nav-empty">First note in {html.escape(thread["short_title"])}</span>'

    if next_post:
        next_html = (
            f'<a class="post-nav-link next" href="../../{html.escape(next_post["path"])}index.html">'
            f'<span class="post-nav-dir">Next &rarr;</span>'
            f'<span class="post-nav-title">{html.escape(next_post["title"])}</span>'
            f"</a>"
        )
    else:
        next_html = f'<span class="post-nav-empty" style="text-align:right;">Latest in {html.escape(thread["short_title"])}</span>'

    thread_href = f'../../{html.escape(thread["path"])}index.html'
    return "\n".join([
        "<!-- POST_NAV_START -->",
        '<nav class="post-nav" aria-label="Post navigation">',
        f"  {prev_html}",
        f'  <a class="post-nav-index" href="{thread_href}">{html.escape(thread["short_title"])}</a>',
        f"  {next_html}",
        "</nav>",
        "<!-- POST_NAV_END -->",
    ])


def main() -> None:
    threads = json.loads(THREADS_JSON.read_text(encoding="utf-8"))
    posts = json.loads(POSTS_JSON.read_text(encoding="utf-8"))

    if not isinstance(threads, list) or not threads:
        raise SystemExit("site/threads.json must be a non-empty JSON list.")
    if not isinstance(posts, list):
        raise SystemExit("site/posts.json must be a JSON list.")

    thread_by_slug = {t["slug"]: t for t in threads}
    posts_by_thread: dict[str, list[dict]] = {t["slug"]: [] for t in threads}
    for p in posts:
        slug = p.get("thread")
        if slug not in thread_by_slug:
            raise SystemExit(f"Post '{p.get('slug')}' references unknown thread '{slug}'.")
        posts_by_thread[slug].append(p)

    # 1. Program home
    INDEX_HTML.write_text(render_program_home(threads, posts), encoding="utf-8")
    print(f"Wrote {INDEX_HTML.relative_to(ROOT)} ({len(threads)} threads, {len(posts)} total posts)")

    # 2. Thread home pages
    for t in threads:
        t_dir = SITE_DIR / t["path"]
        t_dir.mkdir(parents=True, exist_ok=True)
        t_index = t_dir / "index.html"
        t_index.write_text(
            render_thread_home(threads, t, posts_by_thread[t["slug"]]),
            encoding="utf-8",
        )
        print(f"Wrote {t_index.relative_to(ROOT)} ({len(posts_by_thread[t['slug']])} post(s))")

    # 3. Per-thread prev/next navigation inside each post
    for t in threads:
        t_posts = posts_by_thread[t["slug"]]
        for idx, post in enumerate(t_posts):
            post_html_path = SITE_DIR / post["path"] / "index.html"
            if not post_html_path.exists():
                print(f"Skipped missing post file: {post_html_path.relative_to(ROOT)}")
                continue
            text = post_html_path.read_text(encoding="utf-8")
            if not NAV_PATTERN.search(text):
                raise SystemExit(
                    f"Missing <!-- POST_NAV_START --> ... <!-- POST_NAV_END --> in {post_html_path}"
                )
            updated = NAV_PATTERN.sub(render_nav_block(t, t_posts, idx), text, count=1)
            post_html_path.write_text(updated, encoding="utf-8")
            print(f"Synced nav in {post_html_path.relative_to(ROOT)} (thread: {t['slug']})")


if __name__ == "__main__":
    main()
