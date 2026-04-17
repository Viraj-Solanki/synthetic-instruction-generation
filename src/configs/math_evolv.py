from core.pipeline_evolv import evol_instruct
from core.validation_evolv import valid_math

def run():
    evol_instruct(
        input_csv="data/test_math.parquet",
        output_csv="data/test_math_output.parquet",
        domain="math",
        validator=valid_math,
        rounds=4
    )