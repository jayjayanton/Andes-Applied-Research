# Andes Applied Research

A bilingual consultancy based in Quito. The homepage introduces business analytics and automation for small and midsize companies, followed by a fictional inventory example, independent applications and the team's research experience.

- [SME consulting](services.html#business) covers business intelligence, process automation, inventory and operations, market studies, and site selection. Engagements can start with a diagnostic, a custom project or monthly support.
- [Evaluation and environmental advisory](services.html#evaluation) is led by Clemencia Vela, MSc.
- [Data science and geospatial analysis](services.html#analytics) and [digital development](services.html#digital) are led by Jay Oliver.

**Public site:** https://jayjayanton.github.io/Andes-Applied-Research/

## Design and content

The shared design system lives in `css/site.css`; the whole site uses **midnight navy, cobalt, pale blue and copper** to avoid resembling PredioAI's green identity.

- `index.html`: service overview, interactive inventory example (js/retail.js, css/retail.css), tools and team experience.
- `services.html`: business problems, deliverables, specialist services and project process.
- `projects.html` and `js/projects.js`: searchable bilingual case library. Case roles are attributed to individuals and not automatically presented as Andes Applied Research institutional clients.
- `about.html`: two principal profiles and master CV links.
- `publications.html`: research and reports with author/role credit.
- `countries.html`: concise regional experience (not current office locations).
- `contact.html`: direct contacts and topic-specific email drafts. Pass `?service=operations&lang=es` for an example. `js/inquiry.js` reads the existing public email links and opens a draft in the visitor’s email app. There is no server submission.
- `js/main.js`: accessible navigation, English/Spanish switch and persisted preference.

All principal public pages have translations using `data-en` and `data-es`. The switch updates page text, page titles, search inputs and internal language links. Project records include bilingual titles and project descriptions.

## Complete CVs

- **Jay Oliver:** Master PDF hosted by the personal portfolio at `https://jayjayanton.github.io/Website-Portfolio/assets/Jay_Antonio_Oliver_CV.pdf` (complete professional history, not a focused two-page variant).
- **Clemencia Vela:** `documents/Clemencia_Vela_Master_CV.pdf`, generated from editable `documents/clemencia-master.html` by `.github/workflows/build-clemencia-cv.yml`. This fuller CV supersedes the two-page `documents/Clemencia_Vela_CV.pdf` promotional profile for team download links.

The public master CV deliberately omits a private residential street address. Review the career record before any new public update.

## Checks

Run:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs these checks after commits. The master PDF workflow renders, checks page count/text and commits the generated PDF.

## Attribution and privacy

The projects showcase individual prior professional experiences, academic research and independent software. **They do not imply that UN bodies, universities, agencies or employers are current clients of Andes Applied Research.**

PredioAI is credited to Jay Oliver as creator and sole developer. The site links to the live application, not its source repository.
