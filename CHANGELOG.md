# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for link, frequency,
format or license fixes, minor for new sources or niches, major for
changed ids or file formats.

## [1.0.0] - 2026-12-18

### Added

- 65 official open data sources in Brazil grouped in 15 niches (general
  sources, health, law and justice, accounting and taxes, labor, retail,
  real estate and construction, finance and insurance, education, food
  and restaurants, tourism, agribusiness, vehicles and traffic, energy,
  telecom and technology), each with the body, what it publishes, the
  update frequency the source declares, the formats offered, the license
  or terms of use, the link and the check date, in Portuguese, English and
  Spanish.
- A list of 17 sources evaluated and left out, with the reason.
- `data/fontes.json` as the single source, `data/fontes.csv` generated
  from it, and `scripts/build.py`, which validates the data and writes the
  tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
