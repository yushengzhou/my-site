# Data notes — where every fact came from

Owner: A. One line per fact that came from the CV, plus everything I was unsure of and every
answer the user gives in the interview (question, answer, date). If a fact is not here, it is
not in `content/` either.

## Source

- `data/CV_Yusheng Zhou.pdf` — 5 pages, uploaded 2026-12-01 by the user, text extracted to
  `data/cv-text.txt` with `python scripts/ingest_cv.py "data/CV_Yusheng Zhou.pdf" --keep-pdf`.
- The PDF is single-column: page order and date order came out intact, so no reconstruction was
  needed for the timeline.
- **One block was scrambled.** The Awards block (page 2) is a 3-column grid without rules
  (`pdfplumber` finds no tables). The text extractor read it row-wise across the columns and
  produced word salad. I reconstructed it from the word coordinates:

  | Column | Row 1 | Row 2 |
  |---|---|---|
  | left | Travel Award 2024 — CIHR-IGH 2025 Summer Institute in Sex and Gender+ Science | Student Presentation Award 2017 — Hannover Medical School |
  | middle | Student Presentation Award 2018 — Hannover Medical School | Summer project Award — University of Saarland |
  | right | Project Award 2017 — University of Bielefeld | Travel 2016 (University of Saarland) / DAAD PhD program 2016 scholarship |
  
  Not in the schema: awards have no field in `docs/CONTRACT.md`. Held for the user's decision
  (front-page paragraph, a project's `note`, or left out). **Nothing from this table is in
  `content/` yet.**

## Links, from the PDF link annotations (not guessed)

- ORCID `https://orcid.org/0009-0003-6736-6496` — page 1
- LinkedIn `https://www.linkedin.com/in/yusheng-zhou-4a4a16aa/` — page 1
- The email and the phone number also have links in the PDF (`mailto:`, `tel:`). The phone
  number is not in `content/` and never will be; the email is `null` pending the user's answer.

## Privacy pass — what I left out

| In the CV | Where | Decision |
|---|---|---|
| phone number (redacted here on purpose: this file is on git, shared with the group) | page 1 header | **left out** — no field for it, and none should exist |
| city `Toronto, Canada` | page 1 header | not used as an address; Toronto appears only as the workplace location of the current postdoc |
| email address (redacted here, it is in the CV and in the user's answer) | page 1 header | `null` in `person.yml` — asked, default is to leave it out |
| three named referees with their email addresses | page 5 | **left out** — a public site must not publish other people's contact details |
| grant amounts ($306,000 etc.) | page 5 | not published (see gaps); amounts are a decision for the user, not for me |
| unsuccessful grant applications | page 5 | left out — the site is not an audit of funding |
| submitted manuscript under review (JAHA) | page 2 | left out until the user says |

## Timeline — page 1, "Work" and "Education"

| Entry | CV text | Written as |
|---|---|---|
| 1 | "KITE \| Toronto Rehab \| University Health Network (UHN), Post-Doctoral Fellow, Oct 2025 - Ongoing" | employment, 2025-10 → null, note = program name |
| 2 | "The Research Institute of the McGill University Health Centre, Post-Doctoral Fellow, Jan 2023 - Oct 2025" | employment, 2023-01 → 2025-10 |
| 3 | "Hannover Medical School, Graduate Researcher, 2021 - 2022" | employment, 2021 → 2022 (years only, no months invented) |
| 4 | "Hannover Medical School, Ph.D. Public Health, Dec 2016 — Oct 2021" | education, 2016-12 → 2021-10 |
| 5 | "University of Queensland, M.Sc. in Public Health, Sep 2013 — Jul 2015" | education, 2013-09 → 2015-07 |
| 6 | "Zhejiang Chinese Medicine University, B.S. in Chinese Medicine, Sep 2008 — Jul 2013" | education, 2008-09 → 2013-07 |

Open questions this raised, and how they were settled (round 1, 2026-12-01, user chose
"all defaults"):

- **Jul 2015 → Dec 2016, 17 months with nothing in it.** The user chose to leave it empty.
  Nothing added; it stays empty on the timeline and the gap report keeps listing it as an
  open item rather than a mistake.
- **Jan 2022 → Jan 2023, 12 months with nothing in it.** Same: left empty by the user's choice.
- Entry 3 (Graduate Researcher, 2021–2022) overlaps the end of the PhD (Oct 2021). Kept as the
  CV writes it, years only, no months invented, no note added. The user did not explain the
  overlap and I did not guess one.
- A PhD in Germany is usually also paid employment. Written as `education` only, by the user's
  choice; the employment side is not shown.
- Email: the user chose to leave it out. `content/person.yml` keeps `email: null`. A CV email
  address sits in the PDF in `data/`, which is not on git.

## Skills — where each id came from

| id | Evidence in the CV | Merged strings |
|---|---|---|
| `r`, `python` | "Data science (R, Python)" | python3, R programming |
| `statistics` | "Mixed method study design", all analyses described as models | statistical analysis, regression, modelling |
| `large-scale-data-analysis` | "Large-scale database analysis"; UK Biobank, CLSA, national population registers, administrative data | administrative data analysis, big data |
| `intersectional-analysis` | "Intersectional Analysis (SGBA+)" | SGBA+, sex and gender based analysis |
| `latent-class-analysis` | "Clusters of social determinants… a Latent Class Analysis" (oral, 2025) | clustering, LCA |
| `distributed-lag-models` | "distributed lag non-linear models (DLNM)" | DLNM |
| `meta-analysis` | "systematic review and meta-analysis" | systematic review |
| `mixed-methods` | "Mixed method study design", "national mixed-methods study" | mixed methods |
| `participatory-research` | "Qualitative & Participatory Methods", Community-Based Steering Committee | participatory methods, community engagement |
| `gis` | "Geospatial Epidemiology (GIS)" | ArcGIS/QGIS not named in the CV |
| `epidemiology` | "Transdisciplinary epidemiologist", DGEpi talks, taught Epidemiology | — |
| `geospatial-epidemiology` | "Geospatial Epidemiology (GIS)"; guest lecture titled "Geospatial Epidemiology" | spatial epidemiology |
| `social-determinants` | "social and environmental determinants", "Social Determinants of Health" in four paper titles | SDOH, determinants of health |
| `cardiovascular-health` | job descriptions, paper titles | CVD, heart health |
| `climate-health` | "Climate-Health Epidemiology", "Intersectional Climate Research" | heat and health |
| `knowledge-translation` | "Knowledge Translation & Communication" | communication, KT |

Deliberately **not** made into skills: "teamwork", "hard-working" (not in the CV anyway),
software packages (no library or package is named in the CV), languages, refereeing and
supervision (real professional activity, but the graph is about research capability — put them
on the front page instead if wanted), teaching (same reason).

**Python was dropped in round 3** by the user's choice. It is on the CV's skill list, but no
project description in the CV evidences it, and an unevidenced node is a floating dot on the
graph. The claim stays true on the CV; it just has no line yet. Reproducing the step, if it is
ever wanted: add `python` back to `content/skills.yml` and list it in the project that used it,
then run `assemble.py` and `validate_data.py` — the edges are derived, so nothing else changes.

The vocabulary ended at 16 skills, inside the 8–20 range `references/skill-normalisation.md`
asks for. `knowledge-translation` is the only `soft` one, kept because the CV names it as a
skill ("Knowledge Translation & Communication").

## Projects — how the CV's material was grouped

- `greenspace-childhood-weight` — the Hannover school-entry work. Three papers share one data
  source and one question. The fourth (IJHG 2021, data-source comparison) is missing its DOI.
- `atrial-fibrillation-sdoh` — the McGill AF work: Open Heart 2025, Can J Cardiol 2024, JAHA
  under review, plus the LCA oral (2025) and AHA 2023.
- `extreme-heat-cardiovascular` — the review/meta-analysis and the Montreal DLNM analysis.
  Kept as **one** project although they are a review and an original analysis: # TODO the user
  may want them apart.
- `stroke-recovery-sex-gender` — one paper, Int J Stroke 2024. The thinnest of the five.
- `climate-cardio-toronto` — the current UHN work. No artifacts.
- Not made into projects: co-supervised student projects (listed on the front page or left
  out — a supervision list is a different kind of page), peer review, grants (see gaps),
  conference presentations that duplicate a paper.

Project `start`/`end` dates were **inferred from the surrounding appointment**, not from the
CV, which gives publication years and not project durations. The user confirmed all five spans
in round 2 (2026-12-01); the inference is written in a comment above each date in the YAML so
that whoever reads it later knows where the dates came from. The user also chose:

- heat review and Montreal analysis stay **one** project page;
- the stroke paper stays its own project rather than being folded into the AF page;
- the front page should show projects `greenspace-childhood-weight`,
  `atrial-fibrillation-sdoh` and `extreme-heat-cardiovascular` (one from each period of the
  career) — that is B's page to build, noted here because the choice was made in A's round;
- the JAHA paper under review stays **out** of the site until it is accepted.

## DOIs

From the CV itself (link annotations, page 2): `10.1016/j.cjco.2026.02.004`,
`10.1136/openhrt-2025-003732`, `10.1186/s12940-025-01175-6`.
Looked up by title in Crossref, 2026-12-01: `10.1177/17474930241288033`,
`10.1016/j.cjca.2024.02.016`, `10.3390/ijerph17082694`, `10.1007/s00431-018-3118-x`,
`10.1515/pubhef-2019-0081`. Only titles were sent, never a name.
**Not found:** the 2021 *International Journal of Health Geographics* paper (doing, 20(1), 24) —
Crossref was rate-limiting and Europe PMC did not return it. # TODO ask the user for the link.

## Interview log

- **2026-12-01, round 2 — projects.** Five questions (project dates, one or two heat projects,
  which three on the front page, keep the stroke paper as its own page, show the paper under
  review). Answer: *defaults* — the inferred date spans stand, heat stays one page, the stroke
  paper stays its own page, the front page shows projects 1–3, the JAHA paper stays out.
- **2026-12-01, round 3 — skills.** Five questions (the unevidenced Python, the deliberate
  non-merges, soft skills in the graph, awards/teaching/peer review, single-project skills).
  Answer: *defaults* — Python removed from the vocabulary, merges kept as they were,
  `knowledge-translation` kept as the one soft node, no single-project skill re-attached.
- **2026-12-01, the skill itself.** This CV taught the intake skill seven things it did not
  know, now written into `.agents/skills/cv-to-site/` (part A owns that folder): read the PDF's
  link annotations for ORCID, LinkedIn and DOIs; move a CV out of the project root before any
  git command; no personal data in `docs/` or `reports/`, which are on git too; how to rebuild a
  rule-less award grid from word coordinates; Crossref lookups by title only, with 429 back-off
  and "not found" written down; "defaults" as a legitimate answer whose defaults must all be the
  conservative ones; and the awards/teaching/peer-review handover to `reports/front-page-material.md`.
  New reference: `.agents/skills/cv-to-site/references/lookups.md`.
