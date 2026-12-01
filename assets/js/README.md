# assets/js/ — owner: C

Page scripts live here. One file per view, no build step: plain ES modules loaded by the
page templates B writes.

- `graph.js` — draws `build/graph.json` (Cytoscape.js or d3), handles the skills filter.
- Read data with `fetch("/graph.json")` — the build copies `build/*.json` into the site root.

Keep the graph code out of the page: B's template provides `<div id="skill-graph">` and
nothing else.
