#!/usr/bin/env python3
"""Import harvested WordPress Dev Notes JSON into clean static HTML posts + /blog/ redirects.

Usage (already executed for initial migration):
    python3 scripts/import_wp_posts.py /tmp/cbyb_harvest/wp_posts.json
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
POSTS_JSON = SITE_DIR / "posts.json"
CSS_VERSION = "4"


def strip_html(text: str) -> str:
    clean = re.sub(r"<[^>]+>", " ", text)
    clean = html.unescape(clean)
    return re.sub(r"\s+", " ", clean).strip()


def clean_wp_content(raw_html: str) -> str:
    s = raw_html
    # Remove WordPress Gutenberg comments
    s = re.sub(r"<!--\s*/?wp:[^>]*-->\s*", "", s)
    # Remove WordPress-specific class attributes cleanly
    s = re.sub(r'\s+class="wp-[^"]*"', "", s)
    # Rewrite internal c-by-b.ai/blog/<slug>/ links to relative ../<slug>/index.html
    s = re.sub(
        r'https?://(?:www\.)?c-by-b\.ai/blog/([a-z0-9-]+)/?',
        r"../\1/index.html",
        s,
    )
    # Rewrite bare https://c-by-b.ai links to the Agent Control thread home
    s = re.sub(
        r'href="https?://(?:www\.)?c-by-b\.ai/?"',
        'href="../../threads/c-by-b-agent/index.html"',
        s,
    )
    # Wrap figures containing tables with responsive .table-wrap and .data-table
    s = re.sub(
        r"<figure>\s*<table\b([^>]*)>",
        r'<div class="table-wrap"><table class="data-table"\1>',
        s,
    )
    s = re.sub(r"</table>\s*</figure>", "</table></div>", s)
    # Wrap any bare tables too
    s = re.sub(
        r"(?<!table-wrap\">)<table(?![^>]*class=)\b([^>]*)>",
        r'<div class="table-wrap"><table class="data-table"\1>',
        s,
    )
    # Close any unmatched bare table wrappers if added (none expected outside figure)
    return s.strip()


def make_summary(excerpt_html: str, content_html: str, max_len: int = 230) -> str:
    plain = strip_html(excerpt_html) or strip_html(content_html)
    # Remove WordPress trailing "[...]" ellipsis marker
    plain = re.sub(r"\s*\[(?:&hellip;|…|\.\.\.)\]\s*$", "", plain).strip()
    if len(plain) <= max_len:
        return plain
    cut = plain[:max_len].rsplit(" ", 1)[0].rstrip(".,;:")
    return cut + "…"


def format_display_date(iso_date: str) -> str:
    dt = datetime.strptime(iso_date, "%Y-%m-%d")
    return dt.strftime("%B %-d, %Y")


def render_post_html(title: str, iso_date: str, reading_time: str, summary: str, body_html: str) -> str:
    esc_title = html.escape(title)
    esc_summary = html.escape(summary)
    display_date = format_display_date(iso_date)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc_title} — c-by-b.ai</title>
  <meta name="description" content="{esc_summary}">
  <link rel="icon" type="image/png" href="../../gallery/favicons/favicon.png">
  <link rel="stylesheet" href="../../assets/blog.css?v={CSS_VERSION}">
  <script defer data-domain="c-by-b.ai" src="https://plausible.io/js/script.js"></script>
</head>
<body>
  <header class="site-header">
    <div class="site-header-inner">
      <a class="site-brand" href="../../index.html">c-by-b<span>.ai</span></a>
      <nav class="site-nav" aria-label="Site navigation">
        <a href="../../index.html">Home</a>
        <a href="../../threads/c-by-b-agent/index.html">Agent Control</a>
        <a href="../../threads/concept-spectroscopy/index.html">Concept Spectroscopy</a>
        <a href="../../threads/the-cube/index.html">The Cube</a>
        <a href="https://github.com/c-by-b-ai">GitHub</a>
      </nav>
    </div>
  </header>

  <main>
    <article>
      <header class="article-header">
        <p class="eyebrow"><a href="../../threads/c-by-b-agent/index.html" style="color:inherit;text-decoration:none;">C-by-B Agent Control</a> &middot; Dev Note</p>
        <h1 class="article-title">{esc_title}</h1>
        <div class="article-meta">
          <time datetime="{iso_date}">{display_date}</time>
          <span>c-by-b.ai</span>
          <span>{reading_time}</span>
        </div>
      </header>

      <div class="article-body">
{body_html}

        <!-- POST_NAV_START -->
        <!-- POST_NAV_END -->
      </div>
    </article>
  </main>

  <footer class="site-footer">
    <span>c-by-b.ai &mdash; Constraint-by-Balance research program</span>
    <span>Static HTML &middot; Migrated from original Dev Notes archive</span>
  </footer>
</body>
</html>
"""


def render_redirect(title: str, target_rel: str, canonical_url: str) -> str:
    esc_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting — {esc_title}</title>
  <link rel="canonical" href="{canonical_url}">
  <meta http-equiv="refresh" content="0; url={target_rel}">
  <style>body{{font-family:-apple-system,system-ui,sans-serif;padding:2.5rem;color:#182026;background:#fcfcfb;}}a{{color:#0f766e;}}</style>
</head>
<body>
  <p>This page has moved to <a href="{target_rel}">{esc_title}</a>.</p>
</body>
</html>
"""


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 scripts/import_wp_posts.py <wp_posts.json>")
    wp_path = Path(sys.argv[1])
    raw_posts = json.loads(wp_path.read_text(encoding="utf-8"))
    # Sort oldest -> newest
    raw_posts.sort(key=lambda p: (p["date"], p["id"]))

    existing_posts = json.loads(POSTS_JSON.read_text(encoding="utf-8"))
    non_agent_posts = [p for p in existing_posts if p.get("thread") != "c-by-b-agent"]

    imported_entries: list[dict] = []
    for p in raw_posts:
        slug = p["slug"]
        iso_date = p["date"][:10]
        title = html.unescape(p["title"]["rendered"]).strip()
        cleaned_body = clean_wp_content(p["content"]["rendered"])
        # Drop duplicate leading <h1> if WP post body starts with the exact same title
        cleaned_body = re.sub(
            r"^\s*<h1>\s*" + re.escape(title) + r"\s*</h1>\s*",
            "",
            cleaned_body,
            flags=re.IGNORECASE,
        )
        words = len(strip_html(cleaned_body).split())
        reading_mins = max(1, round(words / 220))
        reading_time = f"{reading_mins} min read"
        summary = make_summary(p.get("excerpt", {}).get("rendered", ""), cleaned_body)

        post_dir = SITE_DIR / "posts" / slug
        post_dir.mkdir(parents=True, exist_ok=True)
        (post_dir / "index.html").write_text(
            render_post_html(title, iso_date, reading_time, summary, cleaned_body),
            encoding="utf-8",
        )

        # Backward-compatible /blog/<slug>/ redirect
        redir_dir = SITE_DIR / "blog" / slug
        redir_dir.mkdir(parents=True, exist_ok=True)
        (redir_dir / "index.html").write_text(
            render_redirect(
                title,
                f"../../posts/{slug}/index.html",
                f"https://c-by-b.ai/posts/{slug}/",
            ),
            encoding="utf-8",
        )

        imported_entries.append({
            "slug": slug,
            "thread": "c-by-b-agent",
            "title": title,
            "subtitle": "",
            "date": iso_date,
            "series": "C-by-B Dev Notes",
            "summary": summary,
            "reading_time": reading_time,
            "path": f"posts/{slug}/",
        })
        print(f"Imported {iso_date} | {slug} ({words} words, {reading_time})")

    # Backward-compatible /blog/ index redirect
    blog_root = SITE_DIR / "blog"
    blog_root.mkdir(parents=True, exist_ok=True)
    (blog_root / "index.html").write_text(
        render_redirect(
            "C-by-B Agent Control Architecture & Dev Notes",
            "../threads/c-by-b-agent/index.html",
            "https://c-by-b.ai/threads/c-by-b-agent/",
        ),
        encoding="utf-8",
    )

    merged = imported_entries + sorted(non_agent_posts, key=lambda x: (x["date"], x["slug"]))
    POSTS_JSON.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Updated site/posts.json with {len(merged)} total posts ({len(imported_entries)} imported).")


if __name__ == "__main__":
    main()
