# Pipeline context and conventions

Use these conventions for every project created from this template.

## 1) Data scraping project conventions

- Define the **target website/source** and exact **desired output fields** up front.
- Any relevant numeric or runtime input data must be read from **Azure Cloud Storage**.
- Scraping output must be written back to **Azure Cloud Storage** in a designated output folder.
- Preferred scraping output format: **JSON files**.

## 2) Data extraction project conventions

- Input is the scraping result dataset (usually JSON) produced by the scraping step.
- Perform extraction/transformation, typically using an **Azure-hosted LLM**.
- Write final structured output to **Excel** (`.xlsx`).

## 3) Testing and deployment conventions

- **Testing is always local** and file-based (`local/input` and `local/output`).
- **Deployment uses cloud storage** paths for inputs/outputs.
- Production execution should run via a **recurring cloud function / scheduled cloud job** for scraping or ETL.

## 4) Standard flow

1. Cloud input data available in Azure storage.
2. Scraper reads cloud input and writes JSON results to cloud output.
3. Extraction job reads scraper output, applies extraction/transformation, writes Excel output.
4. Scheduled cloud run keeps pipeline recurring and automated.
