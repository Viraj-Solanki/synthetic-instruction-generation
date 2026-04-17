# src/magpie.py

import argparse
from src.core.magpie_pipeline import run_pipeline


def main():
    parser = argparse.ArgumentParser(description="Magpie Synthetic Data Pipeline")

    parser.add_argument("--domain", type=str, required=True)
    parser.add_argument("--samples_per_subdomain", type=int, default=50)
    parser.add_argument("--max_workers", type=int, default=5)
    parser.add_argument("--output", type=str, default="output.parquet")

    args = parser.parse_args()

    run_pipeline(
        domain=args.domain,
        samples_per_subdomain=args.samples_per_subdomain,
        max_workers=args.max_workers,
        output_path=args.output
    )


if __name__ == "__main__":
    main()