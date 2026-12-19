#!/usr/bin/env python3
"""Synchronize the c-by-b.ai unified static HTML site.

Reads:
    site/threads.json  (major research threads shown on home, menu, and overviews)
    site/posts.json    (ordered oldest -> newest within each thread, tagged with "thread")

Generates / updates:
    site/index.html                          (program home: 3 thread cards + 5 most recent notes)
    site/threads/<slug>/index.html           (two-column c-by-b.ai subsection overview)
    site/threads/<slug>/notes.html           (dedicated Dev Notes / Research Notes archive)
    site/posts/<slug>/index.html             (uniform head, header, article-sheet, post-nav, footer)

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
CSS_VERSION = "5"
RECENT_LIMIT = 5

NAV_PATTERN = re.compile(
    r"<!-- POST_NAV_START -->.*?<!-- POST_NAV_END -->",
    flags=re.DOTALL,
)
HEADER_PATTERN = re.compile(
    r"[ \t]*<header class=\"site-header\">.*?</header>",
    flags=re.DOTALL,
)
FOOTER_PATTERN = re.compile(
    r"[ \t]*<footer class=\"site-footer\">.*?</footer>",
    flags=re.DOTALL,
)
MAIN_OPEN_PATTERN = re.compile(r"<main(?:\s+class=\"[^\"]*\")?>")
MAIN_BLOCK_PATTERN = re.compile(
    r"(<main class=\"article-main\">\s*)(<article>.*?</article>)(\s*</main>)",
    flags=re.DOTALL,
)
MANAGED_HEAD_LINES = re.compile(
    r"^[ \t]*(?:"
    r'<link rel="preconnect" href="https://fonts\.googleapis\.com">'
    r'|<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>'
    r'|<link href="https://fonts\.googleapis\.com/css2\?[^"]+" rel="stylesheet">'
    r'|<link rel="icon" type="image/png" href="[^"]*gallery/favicons/favicon\.png">'
    r'|<link rel="stylesheet" href="[^"]*assets/blog\.css(?:\?v=[^"]*)?">'
    r'|<script defer data-domain="c-by-b\.ai" src="https://plausible\.io/js/script\.js"></script>'
    r")[ \t]*\n?",
    flags=re.MULTILINE,
)


def render_head_extras(prefix: str) -> str:
    return "\n".join([
        '  <link rel="preconnect" href="https://fonts.googleapis.com">',
        '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Recursive:slnt,wght,CASL@-15..0,300..800,0..1&display=swap" rel="stylesheet">',
        f'  <link rel="icon" type="image/png" href="{prefix}gallery/favicons/favicon.png">',
        f'  <link rel="stylesheet" href="{prefix}assets/blog.css?v={CSS_VERSION}">',
        '  <script defer data-domain="c-by-b.ai" src="https://plausible.io/js/script.js"></script>',
    ])


def render_header(threads: list[dict], counts: dict[str, int], prefix: str) -> str:
    menu_items = [f'          <a href="{prefix}index.html">Home</a>']
    menu_items.append('          <div class="menu-divider" role="separator"></div>')
    menu_items.append('          <div class="menu-group-label">Research</div>')
    for t in threads:
        n = counts.get(t["slug"], 0)
        badge = str(n) if n > 0 else "soon"
        notes_label = t.get("notes_label", "Notes")
        menu_items.append(
            f'          <a href="{prefix}{html.escape(t["path"])}index.html">{html.escape(t["short_title"])}</a>'
        )
        menu_items.append(
            f'          <a class="menu-sublink" href="{prefix}{html.escape(t["path"])}notes.html">'
            f'<span>{html.escape(notes_label)}</span>'
            f'<span class="menu-count">{html.escape(badge)}</span></a>'
        )
    menu_items.append('          <div class="menu-divider" role="separator"></div>')
    menu_items.append('          <a href="https://github.com/c-by-b-ai" target="_blank" rel="noopener">GitHub (c-by-b-ai)</a>')
    menu_html = "\n".join(menu_items)

    return f"""  <header class="site-header">
    <div class="site-header-inner">
      <a class="site-brand" href="{prefix}index.html">
        <img class="site-brand-logo" src="{prefix}gallery/logo-medium.png" alt="Constraint-by-Balance logo">
        <span class="site-brand-text">
          <span class="site-brand-title">Constraint-by-Balance</span>
          <span class="site-brand-tagline">Stability at the edge of emergence</span>
        </span>
      </a>
      <details class="site-menu">
        <summary class="site-menu-toggle" aria-label="Toggle navigation menu">
          <span class="hamburger-icon" aria-hidden="true"><span></span><span></span><span></span></span>
          <span class="site-menu-label">Menu</span>
        </summary>
        <nav class="site-menu-panel" aria-label="Site navigation">
{menu_html}
        </nav>
      </details>
    </div>
  </header>"""


def render_footer() -> str:
    return """  <footer class="site-footer">
    <p>Nathan Meyer &middot; Constraint-by-Balance &middot; 2025&ndash;2026 &middot; <a href="mailto:contact@constraint-by-balance.ai">contact@c-by-b.ai</a></p>
    <p class="privacy">This website does not collect, store, or process any personal data from visitors.</p>
  </footer>"""


def render_post_card(post: dict, prefix: str, pill_text: str | None = None) -> str:
    href = f'{prefix}{html.escape(post["path"])}index.html'
    label = pill_text if pill_text else post["series"]
    return "\n".join([
        '      <li class="post-card">',
        '        <div class="post-card-meta">',
        f'          <span class="series-pill">{html.escape(label)}</span>',
        f'          <time datetime="{html.escape(post["date"])}">{html.escape(post["date"])}</time>',
        f'          <span>{html.escape(post["reading_time"])}</span>',
        "        </div>",
        f'        <h2><a href="{href}">{html.escape(post["title"])}</a></h2>',
        f'        <p>{html.escape(post["summary"])}</p>',
        "      </li>",
    ])


def render_program_home(threads: list[dict], counts: dict[str, int], posts: list[dict]) -> str:
    thread_by_slug = {t["slug"]: t for t in threads}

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
  <title>c-by-b.ai — Constraint-by-Balance</title>
  <meta name="description" content="Independent research under the Constraint-by-Balance theme: agent control architectures, Concept Spectroscopy, and The Cube.">
{render_head_extras("")}
</head>
<body>
{render_header(threads, counts, "")}

  <main class="home-main">
    <section class="home-hero">
      <p class="eyebrow">c-by-b.ai &middot; Research Program</p>
      <h1>Constraint-by-Balance</h1>
      <p>Independent research exploring how architectural constraint shapes safety, reliability, and understanding &mdash; from dual-stream agent control prototypes to the geometry of abstract concepts inside frozen language models.</p>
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


def render_thread_home(threads: list[dict], counts: dict[str, int], thread: dict) -> str:
    prefix = "../../"
    accent = html.escape(thread["accent"])

    overview_html = ""
    frag_rel = thread.get("overview_fragment")
    if frag_rel:
        frag_path = SITE_DIR / frag_rel
        if frag_path.exists():
            overview_html = frag_path.read_text(encoding="utf-8").rstrip() + "\n"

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
{render_header(threads, counts, prefix)}

  <main class="thread-page-main">
    <a class="thread-breadcrumb" href="../../index.html">&larr; All research threads</a>
    <header class="thread-page-header">
      <span class="thread-accent-bar accent-{accent}" aria-hidden="true"></span>
      <h1>{html.escape(thread["title"])}</h1>
      <p class="thread-page-subtitle">{html.escape(thread["tagline"])}</p>
    </header>

{overview_html}  </main>

{render_footer()}
</body>
</html>
"""


def render_thread_notes(
    threads: list[dict],
    counts: dict[str, int],
    thread: dict,
    thread_posts: list[dict],
) -> str:
    prefix = "../../"
    accent = html.escape(thread["accent"])
    notes_label = thread.get("notes_label", "Notes")

    if thread_posts:
        list_html = "\n".join(
            render_post_card(p, prefix, p["series"]) for p in thread_posts
        )
        content_html = f"""      <p class="section-label">{len(thread_posts)} {"entry" if len(thread_posts) == 1 else "entries"} (reading order)</p>
      <ul class="post-list">
{list_html}
      </ul>"""
    else:
        empty_msg = (
            "Write-ups for this thread are forthcoming. No Cube experimental results "
            "are published yet. In the meantime, the Concept Spectroscopy notes cover "
            "the pre-Cube work that motivated building a wider observatory."
        )
        content_html = f"""      <section class="empty-thread" aria-label="Notes status">
        <p><strong>{html.escape(thread["status"])}</strong></p>
        <p>{html.escape(empty_msg)}</p>
        <p><a href="../concept-spectroscopy/index.html">&larr; Read Concept Spectroscopy</a></p>
      </section>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(thread["short_title"])} {html.escape(notes_label)} — c-by-b.ai</title>
  <meta name="description" content="{html.escape(thread["intro"])}">
{render_head_extras(prefix)}
</head>
<body>
{render_header(threads, counts, prefix)}

  <main class="notes-main">
    <a class="thread-breadcrumb" href="index.html">&larr; Back to {html.escape(thread["short_title"])}</a>
    <div class="notes-sheet">
      <header class="notes-header">
        <span class="thread-accent-bar accent-{accent}" aria-hidden="true"></span>
        <h1>{html.escape(thread["short_title"])} &mdash; {html.escape(notes_label)}</h1>
        <p>{html.escape(thread["intro"])}</p>
      </header>

{content_html}
    </div>
  </main>

{render_footer()}
</body>
</html>
"""


def render_nav_block(thread: dict, thread_posts: list[dict], idx: int) -> str:
    prev_post = thread_posts[idx - 1] if idx > 0 else None
    next_post = thread_posts[idx + 1] if idx + 1 < len(thread_posts) else None
    notes_label = thread.get("notes_label", "Notes")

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

    notes_href = f'../../{html.escape(thread["path"])}notes.html'
    return "\n".join([
        "<!-- POST_NAV_START -->",
        '<nav class="post-nav" aria-label="Post navigation">',
        f"  {prev_html}",
        f'  <a class="post-nav-index" href="{notes_href}">All {html.escape(notes_label)}</a>',
        f"  {next_html}",
        "</nav>",
        "<!-- POST_NAV_END -->",
    ])


def sync_post_file(
    post_html_path: Path,
    threads: list[dict],
    counts: dict[str, int],
    thread: dict,
    thread_posts: list[dict],
    idx: int,
) -> None:
    text = post_html_path.read_text(encoding="utf-8")
    prefix = "../../"

    # 1. Refresh managed head assets idempotently
    text = MANAGED_HEAD_LINES.sub("", text)
    if "</head>" not in text:
        raise SystemExit(f"Missing </head> in {post_html_path}")
    text = text.replace("</head>", f"{render_head_extras(prefix)}\n</head>", 1)

    # 2. Replace uniform header
    if not HEADER_PATTERN.search(text):
        raise SystemExit(f"Missing <header class=\"site-header\"> in {post_html_path}")
    text = HEADER_PATTERN.sub(render_header(threads, counts, prefix), text, count=1)

    # 3. Ensure <main class="article-main"> and <div class="article-sheet"> wrap <article>
    if not MAIN_OPEN_PATTERN.search(text):
        raise SystemExit(f"Missing <main> in {post_html_path}")
    text = MAIN_OPEN_PATTERN.sub('<main class="article-main">', text, count=1)

    if '<div class="article-sheet">' not in text:
        new_text, n_subs = MAIN_BLOCK_PATTERN.subn(
            r'\1<div class="article-sheet">\n      \2\n    </div>\3',
            text,
            count=1,
        )
        if n_subs != 1:
            raise SystemExit(f"Could not wrap <article> in .article-sheet in {post_html_path}")
        text = new_text

    # 4. Replace per-thread prev/next post navigation
    if not NAV_PATTERN.search(text):
        raise SystemExit(
            f"Missing <!-- POST_NAV_START --> ... <!-- POST_NAV_END --> in {post_html_path}"
        )
    text = NAV_PATTERN.sub(render_nav_block(thread, thread_posts, idx), text, count=1)

    # 5. Replace uniform footer
    if not FOOTER_PATTERN.search(text):
        raise SystemExit(f"Missing <footer class=\"site-footer\"> in {post_html_path}")
    text = FOOTER_PATTERN.sub(render_footer(), text, count=1)

    post_html_path.write_text(text, encoding="utf-8")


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

    counts = {slug: len(plist) for slug, plist in posts_by_thread.items()}

    # 1. Program home
    INDEX_HTML.write_text(render_program_home(threads, counts, posts), encoding="utf-8")
    print(f"Wrote {INDEX_HTML.relative_to(ROOT)} ({len(threads)} threads, {len(posts)} total posts)")

    # 2. Thread overview pages & dedicated notes archive pages
    for t in threads:
        t_dir = SITE_DIR / t["path"]
        t_dir.mkdir(parents=True, exist_ok=True)
        t_posts = posts_by_thread[t["slug"]]

        t_index = t_dir / "index.html"
        t_index.write_text(render_thread_home(threads, counts, t), encoding="utf-8")
        print(f"Wrote {t_index.relative_to(ROOT)}")

        t_notes = t_dir / "notes.html"
        t_notes.write_text(render_thread_notes(threads, counts, t, t_posts), encoding="utf-8")
        print(f"Wrote {t_notes.relative_to(ROOT)} ({len(t_posts)} post(s))")

    # 3. Uniform chrome, article-sheet, and per-thread prev/next nav inside every post
    for t in threads:
        t_posts = posts_by_thread[t["slug"]]
        for idx, post in enumerate(t_posts):
            post_html_path = SITE_DIR / post["path"] / "index.html"
            if not post_html_path.exists():
                print(f"Skipped missing post file: {post_html_path.relative_to(ROOT)}")
                continue
            sync_post_file(post_html_path, threads, counts, t, t_posts, idx)
            print(f"Synced {post_html_path.relative_to(ROOT)} (thread: {t['slug']})")


if __name__ == "__main__":
    main()
