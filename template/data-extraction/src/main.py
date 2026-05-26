"""Starter entrypoint for a data extraction project.

Replace placeholder logic with your transformation / LLM extraction pipeline.
"""

from pathlib import Path


def run_local(local_input_dir: str = "./local/input", local_output_dir: str = "./local/output") -> None:
    Path(local_output_dir).mkdir(parents=True, exist_ok=True)
    # TODO: Read scraping JSON inputs and write structured XLSX output.


if __name__ == "__main__":
    run_local()
