from core.pipeline_evolv import evol_instruct
from core.validation_evolv import valid_code

def run():
    evol_instruct(
        input_csv="code_seed.parquet",
        output_csv="evolv_code_final.parquet",
        domain="code",
        validator=valid_code,
        rounds=4
    )