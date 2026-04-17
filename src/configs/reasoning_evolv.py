from core.pipeline_evolv import evol_instruct
from core.validation_evolv import valid_reasoning

def run():
    evol_instruct(
        input_csv="reasoning_instruction_150_each.parquet",
        output_csv="evolv_reasoning_final.parquet",
        domain="reasoning",
        validator=valid_reasoning,
        rounds=4
    )