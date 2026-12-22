# 2026 APMCM Problem C

Reproducible analysis of acoustic communication and playback responses in African penguins. The original observations and supplementary material are available from the [study archive](https://zenodo.org/records/21376649).

## Reproduce

Use Python 3.10 in a virtual environment and the contest attachment folder containing Data01 through Data11. The default run reproduces the core model comparisons, the selected Q2-to-Q4 route and Figures 1–8 with the frozen seeds. The three optional Supplementary 5 WAV files enable the measured-waveform summaries. Figure 5 reads the archived noise contrasts, which the WAV files reproduce through `--appendix5-noise`. The default also regenerates the paired duration, 30 s planning and external vigilance comparisons. To run only those comparisons with the released core tables, use `--playback-endpoints`. The default also runs the mechanistic models. Run them alone with `--mechanistic`. The same default route is available with `--core`. Use `--archived` for the previous full pipeline and its original outputs, or `--help` for named analyses.

```sh
python -m pip install -r requirements.txt
python main.py --data "/path/to/C-attachments"
```

Both the core and archived figures in `results/` have corresponding CSV and metadata files. To compile the English paper, run `pdflatex -halt-on-error main.tex` twice from `paper/`. Set the team number locally by defining `\TeamNumber` in `paper/team-local.tex` when preparing a team copy.

- [English paper](paper/main.pdf)
- [Section 6 and validation](gates/planning-sensitivity.md) · [675 call-specific results](results/planning_sensitivity.csv) · [Figure 7](results/core_figure7.pdf) · [Figure 8](results/core_figure8.pdf)
- [Core Q1](docs/core-q1.md) ? [Core Q2](docs/core-q2.md) ? [Core Q3](docs/core-q3.md) ? [Core Q4 and reproduction](docs/core-q4.md)
- [Weather, call-distance interactions, vocal information and group latency](docs/mechanistic-models.md)
- [Frozen analysis assumptions and rationale](docs/model-spec.md)
- [Group head-raising duration, 30 s planning and external noise evidence](docs/playback-endpoints.md)
- [Data audit](docs/data-audit.md)
- [Round-one comparisons and model decisions](docs/round1-results.md)
- [Round-two ablations and paired intervals](docs/round2-results.md)
- [Final behavior comparisons and recording-group influence](docs/final-followup-results.md)
- [Creative modeling comparisons and inverse loss limits](docs/creative-results.md)
- [Post hoc checks on sparse masks and inverse loss](docs/posthoc-results.md)
- [Q4 decision rules, variance decomposition and trial design](docs/q4-decision-results.md)
- [Workflow and milestones](workflow.md)
- [Verification and evidence](gates/final.md)

- [Playback grouping, date-block uncertainty and trial precision](docs/playback-dependence.md)

- [Matched distance, loss limits and weighted behaviors](docs/matched-sensitivity.md)
- [Attenuation fits and acquisition-batch sensitivity](docs/physical-attenuation.md)

- [Acoustic transformations and recorded onset](docs/acoustic-onset.md)

- [Hypothetical noise power and responder counts](docs/noise-scenarios.md)

- [Final Figure 2 and noise agreement](docs/final-delivery.md)

- [Strict playback holdouts and crossed resampling](docs/strict-playback.md)

- [False Bay sea-state sensitivity](docs/false-bay.md)

- [WAVERYS and assumed propagation example deletions](docs/example-sensitivity.md)
- [Missing propagation comparisons](docs/missing-propagation.md)
- [Group size in playback and Q4](docs/group-size.md)
- [Vocal counts and contact scenarios](docs/vocal-counts.md)
- [First vocal replies and group event order](docs/first-reply.md)
- [Q4 averages and attainment over the supported annulus](docs/spatial-annulus.md)
- [Q4 ranking by context and behavior priority](docs/context-priority.md)
- [Historical correlation recovery priorities](docs/recovery-priority.md)
- [Q3 response-gap decomposition](docs/behavior-gap.md)
- [Q4 control subtraction and cutoff sensitivity](docs/control-subtraction.md)
- [Q4 behavior model sensitivity](docs/behavior-ablation.md)
- [Q4 distance deletion diagnosis](docs/distance-deletion.md)
- [Monte Carlo precision of Q4 distance-deletion decisions](docs/distance-deletion-mc.md)
- [Fisher planning for three Q4 margins](docs/q4-fisher.md)
- [Q4 allocation under paired response dependence](docs/q4-paired-planning.md)
- [Q4 drift beyond retained playback distances](docs/q4-extrapolation-drift.md)
- [Five-model Q4 tail ablation](docs/q4-tail-ablation.md)
- [Q1 candidate sets for held-out recording groups](docs/q1-candidate-sets.md)
- [Q2 rank changes along a common envelope-weight path](docs/q2-envelope-rank.md)
- [Q2 spectral allocation sensitivity](docs/q2-spectral-allocation.md)
- [Q4 envelope-weight attainment](docs/q4-envelope-attainment.md)
- [Q3 response direction in discordant playback pairs](docs/q3-direction.md)
- [Q2 attenuation shape and representation weights](docs/q2-shape-rank.md)
- [Q4 attenuation-shape propagation](docs/q4-shape-propagation.md)
- [Q4 acoustic and response-loss tradeoffs](docs/q4-net-loss.md)
- [Q4 consecutive-distance attainment](docs/q4-consecutive.md)
- [Q4 loss limits by target distance](docs/q4-target-loss.md)
- [Q4 local and matched uniform noise](docs/q4-matched-noise.md)
- [Q4 response sensitivity at 6 dB](docs/q4-response-sensitivity.md)
- [Appendix 5 matched-power noise simulation](docs/appendix5-noise.md)
- [Supplementary 2 audit of candidate background audio](docs/data-audit.md#supplementary-2-background-audio)

- [Q1 class-prior decision comparison](docs/q1-class-prior.md)

- [Q1 recording-location sensitivity](docs/q1-location.md)

- [Q1 label errors in Q4 monitoring](docs/q1-q4-labels.md)

- [Manual review budget for Q4 monitoring](docs/q4-review-budget.md)

- [Q3 bounds on first-playback responses](docs/q3-first-playback.md)

- [Q3 playback carryover sensitivity](docs/q3-carryover.md)

- [Q4 dependence sensitivity under draw rematching](docs/q4-draw-rematching.md)

- [Q4 draw rematching and consecutive radii](docs/q4-prefix-rematching.md)

- [Cost-sensitive Q1-to-Q4 monitoring](docs/q1-q4-cost.md)

- [Q1-to-Q4 monitoring without acoustic features](docs/q1-q4-prevalence.md)

- [Score-guided manual review for Q4](docs/q4-score-review.md)

- [Q2 forward-distance validation](docs/q2-forward.md)

- [Q2 partial pooling of attenuation exponents](docs/q2-partial-pooling.md)

- [Q4 intermittent noise through 100 m](docs/q4-intermittent-noise.md)

- [Q4 context-dependent opportunity exposure](docs/q4-context-exposure.md)
