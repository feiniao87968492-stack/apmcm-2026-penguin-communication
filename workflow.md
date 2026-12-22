# Workflow and milestones

| Milestone | Evidence |
|---|---|
| 1. Scope and data audit | [Data audit](docs/data-audit.md), four-question scope, model and implementation reviews |
| 2. Baseline | Reproducible analyses and first integrated scenario results |
| 3. Validation | Independent checks, grouped validation, and sensitivity results |
| 4. Paper and reproduction | Evidence review, English manuscript, and clean-checkout reproduction |
| 5. Paired planning sensitivity | [Frozen design](docs/model-spec.md#paired-sensitivity-of-the-30-s-planning-rule), [Section 6](paper/sensitivity.tex), [validation and results](gates/planning-sensitivity.md) |

The project lead integrates the work and maintains the release sequence. Model design, implementation readiness, results, and paper claims receive independent review. Approval to implement the proposed baseline was recorded in the project conversation.


All four milestones are complete. The reproducible baseline is at 5f2639e and independent validation at cedde18. The final paper and evidence gate are linked from the README.

## Round 1 improvements

| Milestone | Evidence |
|---|---|
| Frozen experimental design and paper rubric | [3a7b195](https://github.com/feiniao87968492-stack/apmcm-2026-penguin-communication/commit/3a7b195) |
| Reproducible experiments and adoption decisions | [5e7c49d](https://github.com/feiniao87968492-stack/apmcm-2026-penguin-communication/commit/5e7c49d), [comparison table](docs/round1-results.md) |
| Independent numerical validation and manuscript re-review | [Numerical review](reviews/round1-numeric-review.md), [two manuscript versions and scores](reviews/round1-paper-review.md) |
| Revised English paper and clean-checkout reproduction | [22529a9](https://github.com/feiniao87968492-stack/apmcm-2026-penguin-communication/commit/22529a9), [PDF](paper/main.pdf), [reproduction evidence](gates/final.md) |

## Final follow-up

The [round-two ablations](docs/round2-results.md) and [final follow-up](docs/final-followup-results.md) are complete. The last three comparisons were frozen at 634bd20 and executed at 13c5be8. The English manuscript integrates the evidence from both sets of comparisons. See the [independent numeric verification](reviews/final-followup-numeric-review.md), [manuscript review](reviews/final-followup-paper-review.md) and [reproduction evidence](gates/final.md).
