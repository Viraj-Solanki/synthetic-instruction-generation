import argparse

from configs.math_evolv import run as run_math
from configs.reasoning_evolv import run as run_reasoning
from configs.code_evolv import run as run_code
from configs.science_evolv import run as run_science
from configs.nl_evolv import run as run_nl
from core.pipeline_evolv import evol_instruct
from core.validation_evolv import valid_math, valid_reasoning, valid_code, valid_science, valid_nl


def main():

    parser = argparse.ArgumentParser(
        description="Evolv-Instruct Pipeline for Synthetic Data Generation"
    )

    # -------------------------
    # BASIC OPTIONS
    # -------------------------
    parser.add_argument(
        "--domain",
        type=str,
        choices=["math", "reasoning","nl","science","code"],
        help="Domain to run (math or reasoning)"
    )

    parser.add_argument(
        "--input_file",
        type=str,
        help="Path to input CSV file"
    )

    parser.add_argument(
        "--output_file",
        type=str,
        help="Path to output file (.csv or .parquet)"
    )

    parser.add_argument(
        "--rounds",
        type=int,
        default=4,
        help="Number of evolution rounds (default: 4)"
    )

    parser.add_argument(
        "--max_workers",
        type=int,
        default=8,
        help="Number of parallel workers (default: 8)"
    )

    # -------------------------
    # QUICK RUN MODE
    # -------------------------
    parser.add_argument(
        "--preset",
        action="store_true",
        help="Run using predefined config (math_evolv or reasoning_evolv)"
    )

    args = parser.parse_args()


# -------------------------
# AUTO MIXED MODE
# -------------------------
    if not args.domain:
        if not args.input_file or not args.output_file:
            raise ValueError("Auto mode requires --input_file and --output_file")

        evol_instruct(
            input_file=args.input_file,
            output_file=args.output_file,
            domain=None,  # important
            validator=None,
            rounds=args.rounds,
            max_workers=args.max_workers
        )

        return

    # -------------------------
    # PRESET MODE
    # -------------------------
    if args.preset:

        if args.domain == "math":
            run_math()

        elif args.domain == "reasoning":
            run_reasoning()

        elif args.domain == "code":
            run_code()

        elif args.domain == "science":
            run_science()

        elif args.domain == "nl":
            run_nl()
    
        return
    
    # -------------------------
    # CUSTOM MODE
    # -------------------------
    if not args.input_file or not args.output_file:
        raise ValueError("For custom mode, --input_file and --output_file are required")
    



    elif args.domain == "math":
        validator = valid_math

    elif args.domain == "reasoning":
        validator = valid_reasoning

    elif args.domain == "code":
        validator = valid_code

    elif args.domain == "science":
        validator = valid_science

    elif args.domain == "nl":
        validator = valid_nl

    evol_instruct(
        input_file=args.input_file,
        output_file=args.output_file,
        domain=args.domain,
        validator=validator,
        rounds=args.rounds,
        max_workers=args.max_workers
    )


if __name__ == "__main__":
    main()