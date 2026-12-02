# Andes Applied Research

A bilingual consulting website, rooted in Quito and organized around **four service areas**:

1. **Evaluation & impact** — led by Clemencia Vela, MSc. Independent programme evaluation, environmental advisory, institutional strengthening, stakeholder insight and learning.
2. **Data & geospatial analytics** — led by Jay Oliver. Data engineering, machine learning, remote sensing and GIS, including database cleanup and organization around users' needs. We review duplicate and inconsistent records, standardize fields, consolidate sources and document the resulting structure. Deliverables can include a data dictionary and practical search, filter and export views.
3. **Digital development & workflow automation** — led by Jay Oliver. We develop geospatial applications, dashboards and bilingual websites, and automate recurring data intake, record updates, validation and report generation. Workflows include agreed review steps, operating instructions and a handover to the team. The [digital project showcase](services.html#digital) includes PredioAI and ObraMétrica.
4. **Document writing & production** — we write, edit and structure reports, proposals, executive summaries, standard operating procedures and user manuals. We organize source material, refine language and apply consistent formatting, with editable files, final PDFs and reusable templates as agreed.

Each engagement is scoped to the client's information, tools, intended audience and maintenance needs.

**Public site:** https://jayjayanton.github.io/Andes-Applied-Research/

## Servicios en español

- **Evaluación y asesoría:** evaluamos programas, analizamos impactos ambientales y apoyamos el fortalecimiento institucional y el aprendizaje.
- **Datos y análisis geoespacial:** depuramos y organizamos bases de datos, revisamos duplicados, estandarizamos campos e integramos fuentes. Según las necesidades del equipo, entregamos un diccionario de datos y herramientas de consulta, filtrado y exportación, además de análisis estadístico, SIG y teledetección.
- **Desarrollo digital y automatización:** desarrollamos sitios web, aplicaciones y tableros; automatizamos la recepción de datos, las actualizaciones, las validaciones y los informes periódicos. Incorporamos pasos de revisión, documentación y una entrega guiada al equipo.
- **Redacción y elaboración de documentos:** redactamos y revisamos informes, propuestas, resúmenes ejecutivos, procedimientos operativos y manuales. Organizamos el contenido y su presentación, con archivos editables, versiones finales en PDF y plantillas reutilizables según el alcance acordado.

## Design and content

The shared design system lives in `css/site.css`; the whole site uses **midnight navy, cobalt, pale blue and copper** to avoid resembling PredioAI's green identity.

- `index.html`: clear offering, outcomes, selected evidence and people.
- `services.html`: four service areas, with explicit coverage of document writing, workflow automation, database cleanup and organization, and practical delivery methods.
- `projects.html` and `js/projects.js`: searchable bilingual case library. Case roles are attributed to individuals and not automatically presented as Andes Applied Research institutional clients.
- `about.html`: two principal profiles and master CV links.
- `publications.html`: research and reports with author/role credit.
- `countries.html`: concise regional experience (not current office locations).
- `contact.html`: direct contact routes by practice.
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
