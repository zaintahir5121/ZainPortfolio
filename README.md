# zainabbastahir.com

My portfolio site: plain HTML, CSS and JavaScript, built with a small Python script.

- `build.py`, `extra.py`, `projects.py`: the text and page templates
- `site/`: the finished site
- `functions/`, `server/`, `db/`: contact form, visit records, phone alerts and the private page `/insights` (Cloudflare Pages and D1)
- `python build.py` rebuilds every page, `npm test` checks the visit code

Secrets in Cloudflare Pages (never in this repository): `INSIGHTS_KEY` opens `/insights`, `NTFY_TOPIC` is the private ntfy.sh topic for alerts.

Live at https://zainabbastahir.com
