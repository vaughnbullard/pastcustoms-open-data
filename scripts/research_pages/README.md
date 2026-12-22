# Research changelog and embed page generators

These scripts build https://pastcustoms.com/research/changelog and https://pastcustoms.com/research/embed.

- cards.py writes the 126 SVG card assets (113 country snapshot cards, 10 dataset cards, 3 badges).
  Inputs: the live all-countries JSON saved as allc.json, the live data CSVs under live/data/, and exports/research-hub-stats.json.
- build_pages.py writes research/changelog.html, research/embed.html, assets/research-pages.css and assets/research-embed.js.
  Input: the live Research Hub page saved as live/research/index.html, which supplies the shared head, Caddy header and footer includes, and scripts.

Built output is stored in exports/research/ (pages) and exports/research-cards/ (SVG cards, CSS, JS).
Card asset URLs carry ?v=20261221b because Cloudflare cached earlier 404 responses for the unversioned paths.
