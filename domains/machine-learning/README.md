# Machine-learning research guide

This guide supplements—not replaces—the general checklists. ML research is empirical and computational: a credible result requires a well-defined task, defensible data, meaningful baselines, careful evaluation, and enough detail to inspect the claim.

## Problem formulation
- [ ] Define task, input/output, intended use, users, and deployment context.
- [ ] State the research question and what would count as evidence for or against it.
- [ ] Specify assumptions, threat model (if relevant), and known distribution shifts.
- [ ] Distinguish benchmark performance from real-world utility.

## Data
- [ ] Document source, collection process, licensing, consent, filtering, and exclusions.
- [ ] Check leakage across train/validation/test splits, duplicates, temporal overlap, and contamination.
- [ ] Describe class balance, missingness, label quality, subgroup coverage, and known biases.
- [ ] Preserve dataset versions and preprocessing code.
- [ ] Avoid sharing restricted data; provide access instructions or safe synthetic alternatives.

## Baselines and evaluation
- [ ] Include simple, strong, and relevant prior baselines.
- [ ] Compare under equivalent data, compute, tuning budgets, and evaluation conditions.
- [ ] Choose metrics that match the task and error costs.
- [ ] Report confidence/uncertainty intervals or suitable repeated-run summaries.
- [ ] Run ablations that isolate the contribution of proposed components.
- [ ] Evaluate robustness, calibration, fairness, efficiency, and failure cases when relevant.
- [ ] Inspect qualitative examples without cherry-picking.
- [ ] Separate benchmark tuning from final test evaluation.
- [ ] Document human evaluation protocols, annotator instructions, agreement, and limitations.

## Reproducibility
- [ ] Record code commit, data version, model/checkpoint, tokenizer, dependencies, hardware, and configuration.
- [ ] Record seeds and nondeterministic operations.
- [ ] Report compute budget, training/inference cost, and failed runs where relevant.
- [ ] Provide scripts/configuration for evaluation and model selection.
- [ ] Verify results from a clean environment or independent run.

## Reporting
- [ ] State what the experiments establish—and what they do not.
- [ ] Avoid universal claims from one dataset, benchmark, model family, or prompt.
- [ ] Describe limitations, sensitivity, external validity, and likely failure modes.
- [ ] Disclose use of pretrained models, APIs, human annotators, and AI-assisted writing.
- [ ] Provide model/data cards or equivalent documentation where useful.

## Useful starting resources
- Papers With Code (benchmark and paper discovery; verify original sources).
- Hugging Face documentation (model and dataset tooling).
- MLflow or Weights & Biases (experiment tracking).
- The Turing Way (reproducible and open research).
- NeurIPS, ICML, ICLR, ACL, EMNLP, and domain-specific reporting/checklist guidance.

No single benchmark or leaderboard is a complete measure of model quality. Evaluate against the actual research question and intended context.

## Demonstrating competence

A checked box should mean you can point to a task or artifact showing how you applied the skill—not only that you have read about it. Record the context, evidence, degree of independence, limitations, and a review date in the [research skill evidence log](../../templates/skill-evidence-log.md).
