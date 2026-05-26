"""Starter entrypoint for a data scraping project.

Replace placeholder logic with your source-specific scraper implementation.
"""

from pathlib import Path


def run_local(local_input_dir: str = "./local/input", local_output_dir: str = "./local/output") -> None:
    Path(local_output_dir).mkdir(parents=True, exist_ok=True)
    # TODO: Read local test inputs, scrape source, and write JSON outputs.


if __name__ == "__main__":
    run_local()
