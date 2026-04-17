code_prompt_error_categories = {
    "specification_errors": [
        "ambiguous_requirements",
        "missing_input_specification",
        "missing_output_specification",
        "contradictory_requirements",
        "impossible_constraints",
    ],
    "example_errors": [
        "incorrect_examples",
        "incomplete_examples",
        "wrong_expected_output",
        "test_case_mismatch",
    ],
    "logic_errors": [
        "logic_error_in_instruction",
        "incorrect_algorithm_choice",
        "partial_algorithm_description",
        "circular_definition",
    ],
    "technical_errors": [
        "api_misuse_instruction",
        "nonexistent_library_usage",
        "wrong_function_signature",
        "incorrect_language_syntax_instruction",
        "version_incompatibility",
    ],
    "data_errors": [
        "data_type_confusion",
        "indexing_errors_instruction",
        "off_by_one_instruction",
        "null_none_handling_missing",
    ],
    "constraint_errors": [
        "performance_constraint_conflict",
        "overconstrained_problem",
        "underconstrained_problem",
    ],
    "evaluation_errors": [
        "evaluation_criteria_missing",
        "non_deterministic_requirement",
        "instruction_output_conflict",
    ]
}




math_prompt_error_categories = {
    "specification_errors": [
        "ambiguous_problem_statement",
        "missing_given_values",
        "missing_target_variable",
        "contradictory_conditions",
        "impossible_conditions",
    ],
    "definition_errors": [
        "incomplete_problem_definition",
        "hidden_constraints",
        "overconstrained_problem",
        "underconstrained_problem",
    ],
    "mathematical_logic_errors": [
        "incorrect_equation",
        "misleading_formula_hint",
        "wrong_theorem_reference",
        "invalid_transformation_step",
        "circular_reasoning",
    ],
    "example_errors": [
        "incorrect_example",
        "wrong_final_answer_given",
        "inconsistent_examples",
    ],
    "domain_errors": [
        "domain_not_specified",
        "domain_conflict",
        "invalid_domain_assumption",
    ],
    "edge_case_errors": [
        "edge_case_ignored",
        "division_by_zero_ignored",
        "extraneous_solution_not_addressed",
    ],
    "notation_errors": [
        "notation_ambiguity",
        "notation_inconsistency",
        "unit_inconsistency",
        "dimensionally_incorrect_expression",
    ],
    "visual_errors": [
        "incorrect_graph_description",
        "graph_without_scale_or_labels",
        "misleading_visual_description",
    ],
    "reasoning_errors": [
        "wrong_assumption_of_properties",
        "invalid_generalization",
        "special_case_as_general_case",
        "step_missing_in_derivation",
        "partial_solution_presented",
        "non_rigorous_argument",
    ],
    "calculus_errors": [
        "incorrect_limit_handling",
        "incorrect_derivative_rule",
        "incorrect_integration_rule",
    ],
    "probability_errors": [
        "probability_axiom_violation",
        "counting_double_counting",
        "incorrect_independence_assumption",
    ],
    "optimization_errors": [
        "optimization_condition_missing",
        "boundary_conditions_ignored",
    ],
    "evaluation_errors": [
        "multi_part_question_mismatch",
        "instruction_answer_mismatch",
        "non_deterministic_problem",
        "evaluation_criteria_missing",
    ]
}




science_prompt_error_categories = {
    "specification_errors": [
        "ambiguous_question",
        "missing_given_data",
        "missing_target_variable",
        "contradictory_conditions",
        "impossible_scenario",
    ],
    "measurement_unit_errors": [
        "missing_units",
        "unit_inconsistency",
        "dimensionally_incorrect_equation",
    ],
    "theory_law_errors": [
        "incorrect_law_reference",
        "misleading_formula_hint",
        "invalid_equation",
        "wrong_constant_value",
    ],
    "experiment_errors": [
        "incomplete_experiment_description",
        "boundary_conditions_missing",
        "reaction_condition_missing",
    ],
    "logic_reasoning_errors": [
        "invalid_causal_relationship",
        "correlation_vs_causation_confusion",
        "oversimplified_model",
        "invalid_generalization",
    ],
    "example_errors": [
        "incorrect_example",
        "wrong_expected_result",
        "inconsistent_examples",
    ],
    "representation_errors": [
        "incorrect_graph_interpretation",
        "graph_without_labels",
        "misleading_visual_description",
    ],
    "physics_specific_errors": [
        "incorrect_sign_convention",
        "frame_of_reference_ignored",
        "vector_scalar_confusion",
    ],
    "chemistry_specific_errors": [
        "invalid_reaction_equation",
        "stoichiometry_error_in_prompt",
        "phase_state_missing",
    ],
    "biology_specific_errors": [
        "biological_context_missing",
        "scale_mismatch",
        "incorrect_process_description",
    ],
    "data_errors": [
        "probability_or_stat_error",
        "data_interpretation_error",
    ],
    "evaluation_errors": [
        "multi_part_inconsistency",
        "instruction_output_mismatch",
        "non_deterministic_question",
        "evaluation_criteria_missing",
    ]
}




reasoning_prompt_error_categories = {
    "specification_errors": [
        "ambiguous_task_definition",
        "missing_premises",
        "irrelevant_premises",
        "contradictory_premises",
        "incomplete_information",
    ],
    "logical_fallacies": [
        "non_sequitur",
        "circular_reasoning",
        "false_dichotomy",
        "overgeneralization",
        "hasty_generalization",
        "faulty_analogy",
        "category_error",
    ],
    "formal_logic_errors": [
        "quantifier_scope_ambiguity",
        "negation_confusion",
        "conditional_logic_error",
        "inverse_fallacy",
        "affirming_the_consequent",
        "denying_the_antecedent",
    ],
    "multi_step_reasoning_errors": [
        "multi_step_dependency_missing",
        "step_ordering_error",
        "implicit_assumptions_not_stated",
        "reasoning_gap",
        "partial_reasoning_chain",
    ],
    "decomposition_errors": [
        "misleading_intermediate_goal",
        "incorrect_subproblem_decomposition",
        "goal_condition_mismatch",
    ],
    "constraint_errors": [
        "inconsistent_constraints",
        "constraint_omission",
        "overconstrained_reasoning",
        "underconstrained_reasoning",
    ],
    "temporal_causal_errors": [
        "temporal_reasoning_error",
        "causal_reasoning_error",
        "counterfactual_inconsistency",
    ],
    "probabilistic_errors": [
        "probabilistic_reasoning_error",
        "base_rate_neglect",
        "independence_assumption_error",
    ],
    "representation_errors": [
        "symbolic_representation_error",
        "variable_binding_error",
        "reference_resolution_error",
    ],
    "pattern_errors": [
        "pattern_misidentification",
        "sequence_rule_ambiguity",
        "analogy_mapping_error",
    ],
    "evaluation_errors": [
        "instruction_output_mismatch",
        "multiple_valid_answers_not_acknowledged",
        "evaluation_criteria_missing",
    ]
}






nl_prompt_error_categories = {
    "specification_errors": [
        "ambiguous_instruction",
        "missing_input_text",
        "missing_output_requirement",
        "contradictory_tone_or_style",
        "impossible_transformation",
    ],
    "context_errors": [
        "incomplete_context",
        "irrelevant_context",
        "context_contradiction",
    ],
    "example_errors": [
        "incorrect_example_output",
        "inconsistent_examples",
        "example_input_output_mismatch",
    ],
    "style_tone_errors": [
        "tone_specification_ambiguity",
        "style_definition_missing",
        "register_mismatch",
        "audience_mis_specification",
    ],
    "formatting_errors": [
        "length_constraint_conflict",
        "formatting_inconsistency",
        "structure_requirement_missing",
    ],
    "task_structure_errors": [
        "instruction_overlap",
        "task_boundary_unclear",
        "multi_step_instruction_missing_links",
    ],
    "semantic_errors": [
        "semantic_drift_instruction",
        "paraphrase_constraint_conflict",
        "summarization_scope_unclear",
    ],
    "translation_errors": [
        "translation_direction_missing",
        "mixed_language_instruction",
        "incorrect_translation_example",
    ],
    "reference_errors": [
        "coreference_ambiguity",
        "entity_resolution_missing",
        "inconsistent_named_entities",
    ],
    "language_rule_errors": [
        "grammar_rule_misguidance",
        "spelling_variant_conflict",
        "punctuation_rule_ambiguity",
    ],
    "bias_subjectivity_errors": [
        "biasing_instruction",
        "subjectivity_without_criteria",
    ],
    "evaluation_errors": [
        "non_deterministic_output",
        "evaluation_criteria_missing",
        "instruction_output_mismatch",
    ]
}