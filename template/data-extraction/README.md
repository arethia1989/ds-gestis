# Data extraction template

## Purpose

Read scraping results and produce structured Excel output.

## Configure

- Set extraction schema and model settings in `config/extractor.config.example.json`.
- Use scraping JSON output as input.

## Local testing

- Put scraping-result samples in `local/input/`.
- Run extraction locally.
- Verify `.xlsx` output in `local/output/`.

## Deployment

- Use Azure storage input/output paths.
- Run as recurring ETL cloud function / scheduled job.
