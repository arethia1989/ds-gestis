# Reusable project template

This template is designed to be copied when starting a new project.

## Included project types

- `data-scraping/`: Website/source scraping into Azure Cloud Storage JSON output.
- `data-extraction/`: Transformation/extraction from scraping results into structured Excel output.

## Quick start

1. Copy this `template/` directory into a new project repository.
2. Keep `context.md` and adapt target source, fields, Azure paths, schedules, and model/provider settings.
3. Start local development using files under each project's `local/` folder.
4. Deploy by wiring cloud storage paths and scheduled cloud execution.

## Inspired-by skills approach

This template adapts practical ideas from the skills-style workflow:

- Establish shared project language and constraints in `context.md`.
- Clarify requirements before coding (source, fields, schema, schedules).
- Work in small, testable increments with local feedback loops.
- Keep architecture/docs close to the project starter structure for reuse.
