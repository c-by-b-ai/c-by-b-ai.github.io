# c-by-b.ai

Public static HTML website for **c-by-b.ai** (the Constraint-by-Balance research program) — consolidating the original Constraint-by-Balance overview, demo video, 14 migrated Dev Notes posts, Concept Spectroscopy (Parts 1–2), and The Cube into one clean **GitHub Pages** site with zero server, zero database, and zero WordPress maintenance.

## Repository Layout

```text
c-by-b-web/
  .github/workflows/pages.yml           # Auto-deploys site/ to GitHub Pages on push to main
  site/                                 # Published static web root
    CNAME                               # Custom domain (c-by-b.ai)
    .nojekyll                           # Disables Jekyll processing
    threads.json                        # Major research threads shown as cards on index.html
    posts.json                          # Chronological post registry (16 posts across threads)
    index.html                          # Auto-generated program home (3 cards + 5 recent notes)
    assets/
      blog.css                          # Shared editorial stylesheet
    gallery/                            # Harvested C-by-B logo, favicon, diagram & PoC demo video
    threads/
      c-by-b-agent/                     # Overview fragment + full 14-post Dev Notes archive
      concept-spectroscopy/             # Concept Spectroscopy thread home (Parts 1–2)
      the-cube/                         # The Cube thread home (upcoming)
    posts/                              # 16 static HTML posts (14 Dev Notes + Parts 1–2)
    blog/                               # Backward-compatible redirects from old WordPress URLs
  scripts/
    sync_blog_nav.py                    # Regenerates home, thread pages & per-thread prev/next nav
    import_wp_posts.py                  # One-time WordPress JSON importer (for provenance)
    build_comms_figures.py              # Matplotlib generator for reference PNG/SVG figures
```

## Adding a Post

1. Create `site/posts/<slug>/index.html` using `../../assets/blog.css?v=4` and include these markers where the prev/next bar should sit:
   ```html
   <!-- POST_NAV_START -->
   <!-- POST_NAV_END -->
   ```
2. Add an entry to `site/posts.json` in reading order with `"thread"` set to one of the slugs in `site/threads.json` (`c-by-b-agent`, `concept-spectroscopy`, or `the-cube`).
3. Run:
   ```bash
   python3 scripts/sync_blog_nav.py
   ```
4. Commit and push to `main`. GitHub Actions publishes `site/` automatically.

## GitHub Pages & Namecheap DNS Setup

1. Create a public GitHub repo named `c-by-b-ai/c-by-b-ai.github.io` and push `main`.
2. In GitHub **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.
3. In **Namecheap → Domain List → Manage → Advanced DNS**, add these 5 records:
   - `A` `@` → `185.199.108.153`
   - `A` `@` → `185.199.109.153`
   - `A` `@` → `185.199.110.153`
   - `A` `@` → `185.199.111.153`
   - `CNAME` `www` → `c-by-b-ai.github.io`
4. Back in GitHub **Settings → Pages**, confirm **Custom domain** shows `c-by-b.ai` and enable **Enforce HTTPS** once DNS verifies.
