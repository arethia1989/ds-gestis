# Data scraping template

## Purpose

Scrape a target source and write JSON output to Azure Cloud Storage.

## Configure

- Set source URL/target and required fields in `config/scraper.config.example.json`.
- Map input/output cloud locations (Azure Blob/Storage paths).

## Local testing

- Put test input files in `local/input/`.
- Run scraper locally.
- Verify JSON output in `local/output/`.

## Deployment

- Switch local paths to Azure storage paths.
- Run on a recurring cloud function / scheduled job.
