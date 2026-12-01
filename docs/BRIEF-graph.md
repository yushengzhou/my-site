# Brief — Graph & Integrations  ·  branch `w1-g6-3-graph`

You build the skill graph, the skills-by-project filter, and the scripts that pull in papers,
posters, slides and code.
Read `docs/CONTRACT.md` first. Hand this file to your agent at the start of a session.

## You write

`scripts/build_graph.py` · `scripts/fetch_orcid.py` · `scripts/fetch_github.py`
· `assets/js/**` · `data/cache/**` (git-ignored)

## Never touch

`content/**` · `_quarto.yml` · `*.qmd` · `assets/css/**`
Exception you negotiate with B: the one `<div id="skill-graph">` shell and the filter
controls on `skills.qmd`.

## You start against fake data

`cp examples/sample-data.json build/site-data.json`, then `python scripts/build_graph.py`.
A minimal bipartite graph builder already works; layout, colours, clustering and the
filter are yours.

## Deliverables

1. `build/graph.json` — skills and projects as nodes, `edges` as links (works, minimal)
2. `assets/js/graph.js` — draws it (Cytoscape.js or d3), colour by `category`, node size by
   `degree`, click a skill to highlight the projects that use it and click a project to
   highlight its skills. Keyboard reachable and readable on a phone.
3. The skills-by-project view — the same data, so the two views can never disagree
4. `scripts/fetch_orcid.py` — real implementation, cached in `data/cache/`
5. `scripts/fetch_github.py` — real implementation, cached in `data/cache/`
6. Artifact enrichment: DOI → Crossref/OpenAlex metadata → title, year, thumbnail suggestion

## Done when

A CV with a skill used by one project and a skill used by four both look sensible, the graph
is readable without a mouse, and every network call is cached so a second run makes none.

## First three tasks

1. Draw the sample graph and look at it. The code is easy; the layout is the work.
2. Implement the click-to-filter interaction, which is what makes the graph useful rather
   than decorative.
3. Then the two fetch scripts, with caching from the first line — the workshop shares one
   internet address and the free limits are collective.

## The traps in this job

- **Google Scholar has no API.** Do not promise it. ORCID is the replacement, and it is what
  you should build. LinkedIn has no public API at all — a manual link only.
- **Rate limits are shared by everyone in the workshop.** Cache to `data/cache/`, one request
  per second, and never loop over hundreds of records.
- Design the graph for the reader: an unlabelled hairball of 40 nodes is worse than a list.
