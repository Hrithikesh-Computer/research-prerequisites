# Evidence appraisal field guide

**Inspected baseline:** [`main` at `cf2b099d334f247028e03b51f700c019da48d144`](https://github.com/Hrithikesh-Computer/research-prerequisites/commit/cf2b099d334f247028e03b51f700c019da48d144).

## Purpose and boundary

This repository is a domain-agnostic foundation for planning, conducting, evaluating, communicating, and preserving research. Its own README calls it a starting point, not a universal accreditation standard. Requirements vary by discipline, institution, jurisdiction, funder, and study design.

## A practical evidence chain

1. **Question:** state the claim or research question before selecting evidence.
2. **Source:** record the origin, authoring context, date, version, and retrieval method.
3. **Method:** inspect how the evidence was produced, sampled, measured, and analyzed.
4. **Limitations:** record confounders, missing data, selection effects, uncertainty, and applicability.
5. **Reproduction:** preserve the exact source, configuration, code, and environment needed to repeat the analysis.
6. **Claim:** phrase conclusions no more strongly than the evidence supports.
7. **Review:** record who checked the evidence, when, and what would falsify the interpretation.

Use the repository's [evidence appraisal checklist](../checklists/evidence-appraisal.md), [research design checklist](../checklists/research-design.md), [reproducibility checklist](../checklists/reproducibility-open-research.md), and [lab notebook template](../templates/lab-notebook.md) as the operational artifacts.

## Status discipline

Reading a resource is not proof of competence. The README asks users to mark a skill complete only when they can demonstrate it in a real task. Items that do not apply should be marked not applicable with a reason rather than silently omitted.

## Failure modes

- Treating a source's prestige as a substitute for method appraisal.
- Quoting a result without its population, method, uncertainty, or date.
- Treating correlation, activity, or benchmark fit as causal proof.
- Losing the exact dataset/configuration needed to reproduce a result.
- Using one discipline's checklist as a universal compliance standard.
- Marking a skill complete based on exposure rather than demonstrated work.

## Verification

The repository includes a Markdown-link workflow at `.github/workflows/markdown-check.yml` and `tests/test_check_markdown_links.py`. This note does not claim a current passing workflow run.

## Open measurement

Checklist adoption, reproducibility rate, inter-reviewer agreement, and research outcome improvement: `NOT_MEASURED`. These are not implied by the presence of templates.

## Proof anchors

- `README.md`
- `checklists/evidence-appraisal.md`
- `checklists/research-design.md`
- `checklists/reproducibility-open-research.md`
- `templates/lab-notebook.md`
- `tests/test_check_markdown_links.py`


---

## Editorial provenance

This note is part of the Ritikesh Nimje engineering portfolio. It documents inspected repository artifacts; implementation authorship and third-party attribution remain governed by Git history and the repository's `LICENSE`/`NOTICE` files. The writing convention is consistent across projects: shipped behavior, failure boundary, verification, and open evidence.
