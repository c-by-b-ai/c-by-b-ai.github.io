# c-by-b.ai

Public static HTML website for **c-by-b.ai** (the Constraint-by-Balance research program) — deployed directly to **GitHub Pages** with zero server, zero database, and zero runtime JavaScript.

## Repository Layout

```text
c-by-b-blog/
  .github/workflows/pages.yml           # Auto-deploys site/ to GitHub Pages on push to main
  site/                                 # Published static web root
    CNAME                               # Custom domain (c-by-b.ai)
    .nojekyll                           # Disables Jekyll processing
    threads.json                        # Major research threads shown as cards on index.html
    posts.json                          # Chronological post registry (each tagged with "thread")
    index.html                          # Auto-generated program home
    assets/
      blog.css                          # Shared editorial stylesheet (offline-safe, zero CDN)
    threads/
      c-by-b-agent/index.html           # C-by-B Agent Control Architecture
      concept-spectroscopy/index.html   # Concept Spectroscopy (Parts 1–2)
      the-cube/index.html               # The Cube
    posts/
      catching-abstract-concepts/       # Part 1 + 5 diagrams
      xmodel-concept-transfer/          # Part 2 + 5 diagrams & collapsible reference charts
  scripts/
    sync_blog_nav.py                    # Regenerates home, thread pages & per-thread prev/next nav
    build_comms_figures.py              # Matplotlib generator for reference PNG/SVG figures
```

## Adding a Post (or Migrating a WordPress Post)

1. Create `site/posts/<slug>/index.html` using `../../assets/blog.css?v=3` and include these markers where the prev/next bar should sit:
   ```html
   <!-- POST_NAV_START -->
   <!-- POST_NAV_END -->
   ```
2. Add an entry to `site/posts.json` in chronological order (oldest first, newest last) with `"thread"` set to one of the slugs in `site/threads.json` (`c-by-b-agent`, `concept-spectroscopy`, or `the-cube`).
3. Run:
   ```bash
   python3 scripts/sync_blog_nav.py
   ```
4. Commit and push to `main`. GitHub Actions publishes `site/` automatically.

## GitHub Pages & Namecheap DNS Setup

1. Create a public GitHub repo (e.g., `c-by-b-ai/c-by-b-blog`) and push `main`.
2. In GitHub **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.
3. In **Namecheap → Domain List → Manage → Advanced DNS**, add these 5 records (replacing `<github-username>` with your account or org, e.g., `c-by-b-ai`):
   - `A` `@` → `185.199.108.153`
   - `A` `@` → `185.199.109.153`
   - `A` `@` → `185.199.110.153`
   - `A` `@` → `185.199.111.153`
   - `CNAME` `www` → `<github-username>.github.io`
4. Back in GitHub **Settings → Pages**, confirm **Custom domain** shows `c-by-b.ai` and enable **Enforce HTTPS** once DNS verifies.
