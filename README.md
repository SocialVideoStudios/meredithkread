# Meredith K. Read — website

Static site for Meredith K. Read, Christian women's conference speaker. Hosted on The Website Company.

## Layout

- `src/` — shared `styles.css` and `site.js`
- `build.py` — page templates and content; writes the finished site to `site/`
- `site/` — the built static site (upload this folder's contents)

## Build

```sh
SITE_URL=https://your-site-url REGISTER_URL=https://ticket-link python3 build.py
```

- `SITE_URL` — use `siteUrl` from The Website Company status endpoint. It fills the canonical, `og:url` and `og:image` tags.
- `REGISTER_URL` — the Dwell Gathering ticket link for the "Register now" button.
- `MEDIA_BASE` — optional base URL for images (defaults to the current WordPress uploads folder).

## Deploy

Zip the contents of `site/` (with `index.html` at the top level) and upload it to The Website Company:

```sh
cd site && zip -qr ../site.zip . && cd ..
curl -X POST -H "Authorization: Bearer $TWC_ACCESS_CODE" \
  -F file=@site.zip \
  https://thewebsitecompany.com/api/sites/f9a0e3d190f3c7d8ccfc80a00895c9e9/files
```

Keep the access code in the `TWC_ACCESS_CODE` environment variable. Never commit it.
