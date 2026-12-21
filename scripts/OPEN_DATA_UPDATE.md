# Updating the 2027 Affordability Index open data after a sprint

1. Pull the live inputs from EC2 into a SRC dir: assets/calculator-data.json, data/qol/*.json, data/hubcopy/*.json from /opt/pastcustoms-build/work/sitebuild, /var/www/pastcustoms/expat/*.html into SRC/hubs/, and the live /var/www/pastcustoms/2027-us-expat-cost-visa-affordability-index.html as SRC/template.html.
2. Run: python3 scripts/update_affordability_index.py --src SRC --out OUT --repo <github checkout> --date YYYY-MM-DD
   It stops if any live country lacks a verified treaty, totalization, or visa label.
3. Back up only the three live files, copy OUT files to /var/www/pastcustoms (owner pcpublish), verify HTTP 200 and counts.
4. Push the repo copies (data/2027-us-expat-affordability-index.json, .csv, README.md) to GitHub.
