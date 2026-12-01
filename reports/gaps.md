# Gap report

Generated from `build/site-data.json`, `data/cv-text.txt` on 2026-12-01.

**Blocking**: 12 · **Important**: 6 · **Nice**: 4

## Blocking (12)

- [ ] **person.name** — empty or still the template
  → ask: what is your name?
- [ ] **person.affiliation** — empty or still the template
  → ask: what is your affiliation?
- [ ] **timeline[0] (TODO PhD in ...).role** — empty
  → ask: which role is this entry?
- [ ] **timeline[0] (TODO PhD in ...).org** — empty
  → ask: which org is this entry?
- [ ] **timeline[1] (TODO Research Assistant).role** — empty
  → ask: which role is this entry?
- [ ] **timeline[1] (TODO Research Assistant).org** — empty
  → ask: which org is this entry?
- [ ] **timeline[2] (TODO MSc in ...).role** — empty
  → ask: which role is this entry?
- [ ] **timeline[2] (TODO MSc in ...).org** — empty
  → ask: which org is this entry?
- [ ] **projects** — no projects at all
  → ask: which 3-5 pieces of work should have their own page?
- [ ] **content/person.yml** — still contains 8 placeholder(s)
  → ask: fill this in, or delete the file if it is not needed
- [ ] **content/skills.yml** — still contains 1 placeholder(s)
  → ask: fill this in, or delete the file if it is not needed
- [ ] **content/timeline.yml** — still contains 10 placeholder(s)
  → ask: fill this in, or delete the file if it is not needed

## Important (6)

- [ ] **timeline[0] (TODO PhD in ...).end** — no end date, so it shows as ongoing
  → ask: is TODO PhD in ... still ongoing? If it ended, which month?
- [ ] **skill python** — used by no project - a floating dot on the graph
  → ask: which project did Python belong to, or shall I drop it?
- [ ] **skill r** — used by no project - a floating dot on the graph
  → ask: which project did R belong to, or shall I drop it?
- [ ] **skill statistics** — used by no project - a floating dot on the graph
  → ask: which project did Statistics belong to, or shall I drop it?
- [ ] **skill gis** — used by no project - a floating dot on the graph
  → ask: which project did GIS belong to, or shall I drop it?
- [ ] **skill science-communication** — used by no project - a floating dot on the graph
  → ask: which project did Science communication belong to, or shall I drop it?

## Nice (4)

- [ ] **person.email** — a public email will be scraped by spam bots
  → ask: show it anyway, or omit it?
- [ ] **skill statistics** — never appears in the CV text
  → ask: was this added by hand? Check the spelling with the CV
- [ ] **skill gis** — never appears in the CV text
  → ask: was this added by hand? Check the spelling with the CV
- [ ] **skill science-communication** — never appears in the CV text
  → ask: was this added by hand? Check the spelling with the CV

Turn each item into one short question (see `.agents/skills/cv-to-site/references/gap-report.md`). Never fill a gap with a guess.
