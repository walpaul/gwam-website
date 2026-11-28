# GWAM website

Source for https://gwamholdingstz.com, hosted on GitHub Pages from the root of the `main` branch.

- `index.html`: the whole site (styles and scripts are inside it)
- `images/`: photos, resized for the web with location data removed
- `CNAME`: the custom domain for GitHub Pages

Contact details are set in one place, the `CONTACT` block near the bottom of `index.html`.

## Swahili version

`sw.html` is generated from `index.html`; don't edit it by hand. After changing `index.html`,
add any new English text and its Swahili to `_tools/sw.json`, then run:

    python3 _tools/build_sw.py

The script lists any text that still has no translation. Folders starting with `_` are not published.
