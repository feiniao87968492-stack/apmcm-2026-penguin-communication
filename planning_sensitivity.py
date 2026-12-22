"""Paired perturbations of the 30 s acoustic and behavioral planning rule."""
from itertools import product

import numpy as np
import pandas as pd

import core_q2
import mechanistic_propagation as propagation
from core_paper_figures import CALL_LABELS, INK, ORANGE, TEAL, save_figure
from mechanistic_q4 import DISTANCES, conditional_information, noisy_fidelity
from q3 import CALLS


NOISE = (0., 1.5, 3., 4.5, 6.)
TRANSFER = (0., .25, .50, .75, 1.)
FLOORS = (.45, .50, .55)
REFERENCE = (3., 1., .50, .50)
FACTORS = ["noise_db", "transfer", "fidelity_floor", "response_floor"]
TARGET = np.searchsorted(DISTANCES, 100.)


def prefix_lengths(curves):
    """Count the initial run, including the case where all nodes pass."""
    return {floor: np.logical_and.accumulate(curves >= floor, axis=1).sum(axis=1)
            for floor in FLOORS}


def summarize_call(climate, risk, channel, index):
    parameters, alpha = climate
    specific, pooled, previous, information = channel
    clean = core_q2.absorption_curve(DISTANCES, parameters[:, index], alpha[:, index])
    natural, control = risk[30][:, index]
    excess = np.maximum(natural - control, 0.)
    prefixes = {}
    probabilities = {}
    for noise in NOISE:
        fidelity = noisy_fidelity(clean, parameters[:, index, :1], 10**(noise/10)) if noise else clean
        acoustic = prefix_lengths(fidelity)
        loss = np.zeros_like(clean)
        if noise and information[index] > 0:
            retained = conditional_information(specific[index], pooled, previous[index],
                                               (fidelity / clean)**2)
            loss = (1 - retained / information[index]) * excess
        for transfer in TRANSFER:
            response = natural - transfer * loss
            probabilities[noise, transfer] = np.median(response[:, TARGET])
            behavioral = prefix_lengths(response)
            for first, second in product(FLOORS, repeat=2):
                prefixes[noise, transfer, first, second] = np.minimum(acoustic[first], behavioral[second])

    reference = DISTANCES[np.maximum(prefixes[REFERENCE] - 1, 0)]
    rows = []
    for setting, counts in prefixes.items():
        radius = DISTANCES[np.maximum(counts - 1, 0)]
        intervals = np.quantile([radius, radius - reference], propagation.PERCENTILES,
                                axis=1, method="inverted_cdf")
        rows.append(dict(
            call=CALLS[index], **dict(zip(FACTORS, setting)), draws=len(counts),
            p05_m=intervals[0, 0], median_m=intervals[1, 0], p95_m=intervals[2, 0],
            change_p05_m=intervals[0, 1], change_median_m=intervals[1, 1],
            change_p95_m=intervals[2, 1], reach_100m=np.mean(counts > TARGET),
            p30_100m=probabilities[setting[:2]], below_support=np.sum(counts == 0),
            above_support=np.sum(counts == len(DISTANCES)),
        ))
    return pd.DataFrame(rows)


def export(figure, data, output, name, **metadata):
    figure.savefig(output / f"{name}.pdf", metadata={"CreationDate": None})
    save_figure(figure, data, output, name, draws=propagation.DRAWS,
                seed=propagation.SEED, source="planning_sensitivity.csv", **metadata)


def plot_grid(rows, output):
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    nominal = rows.loc[rows.fidelity_floor.eq(.5) & rows.response_floor.eq(.5)]
    scale = LinearSegmentedColormap.from_list("radius", ["#f3f7f5", "#9ecfc6", "#368e8b", "#103e54"])
    figure, axes = plt.subplots(1, 3, figsize=(6.45, 2.65), sharey=True)
    figure.subplots_adjust(left=.113, right=.99, top=.855, bottom=.35, wspace=.075)
    for axis, call, label, letter in zip(axes, CALLS, CALL_LABELS, "ABC"):
        matrix = nominal.loc[nominal.call.eq(call)].pivot(
            index="transfer", columns="noise_db", values="median_m").to_numpy()
        image = axis.imshow(matrix, cmap=scale, vmin=20, vmax=150, aspect="auto")
        for (column, row), value in np.ndenumerate(matrix.T):
            axis.text(column, row, f"{value:g}", ha="center", va="center",
                      color="white" if value >= 105 else "#11232d", fontsize=7)
        axis.set_title(f"{letter}   {label}", loc="left", fontweight="bold", pad=6)
        axis.set_xticks(range(len(NOISE)), [f"{level:g}" for level in NOISE])
        axis.set_yticks(range(len(TRANSFER)), [f"{level:.2f}" for level in TRANSFER])
        axis.set_xticks(np.arange(.5, len(NOISE)-1), minor=True)
        axis.set_yticks(np.arange(.5, len(TRANSFER)-1), minor=True)
        axis.grid(which="minor", color="white", lw=.65)
        axis.tick_params(which="both", length=0)
        axis.spines[:].set_visible(False)
    axes[0].set_ylabel("Transfer fraction")
    axes[1].set_xlabel("Added noise (dB)")
    bar = figure.colorbar(image, cax=figure.add_axes([.405, .134, .52, .045]),
                          orientation="horizontal", ticks=[20, 50, 75, 100, 125, 150])
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0)
    figure.text(.36, .156, "Median radius (m)", ha="right", va="center")
    export(figure, nominal, output, "core_figure7", statistic="Median prefix radius (m)",
           floors=[.5, .5], support_m=[20, 150])


def plot_changes(rows, output):
    import matplotlib.pyplot as plt

    settings = (("Noise (dB)", (1.5, 4.5)), ("Transfer", (0., .5)),
                ("Fidelity floor", (.45, .55)), ("Response floor", (.45, .55)))
    cases = []
    for factor, (label, levels) in enumerate(settings):
        for level in levels:
            case = list(REFERENCE)
            case[factor] = level
            cases.append(rows.loc[rows[FACTORS].eq(case).all(axis=1)].assign(
                perturbation=f"{label}   {level:g}"))
    changes = pd.concat(cases, ignore_index=True)
    figure, axes = plt.subplots(1, 3, figsize=(6.45, 2.93), sharey=True)
    figure.subplots_adjust(left=.238, right=.99, top=.88, bottom=.2, wspace=.09)
    for axis, call, label, letter in zip(axes, CALLS, CALL_LABELS, "ABC"):
        part = changes.loc[changes.call.eq(call)]
        axis.set_title(f"{letter}   {label}", loc="left", fontweight="bold", pad=6)
        for boundary in (1.5, 3.5, 5.5):
            axis.axhline(boundary, color="#dce4e6", lw=.6)
        axis.axvline(0, color="#93a2aa", lw=.8)
        for position, row in enumerate(part.itertuples()):
            center = row.change_median_m
            color = ORANGE if center < 0 else TEAL if center > 0 else INK
            axis.hlines(position, 0, center, color=color, alpha=.35, lw=2.5)
            axis.errorbar(center, position, xerr=[[center-row.change_p05_m], [row.change_p95_m-center]],
                          fmt="o", ms=3, capsize=2, color=color, lw=1, mew=.9)
            end = row.change_p05_m if center < 0 else row.change_p95_m
            axis.annotate(f"{center:+g}" if center else "0", (end, position),
                          xytext=(-4 if center < 0 else 4, 0), textcoords="offset points",
                          ha="right" if center < 0 else "left", va="center", fontsize=7.2, color=color)
        axis.set(yticks=range(len(part)), yticklabels=part.perturbation,
                 ylim=(len(part)-.5, -.5), xlim=(-41, 80), xticks=(-20, 0, 20, 40, 60))
        axis.tick_params(length=0)
        axis.spines[:].set_visible(False)
    axes[1].set_xlabel("Paired change in radius (m)", labelpad=5)
    export(figure, changes, output, "core_figure8", reference=dict(zip(FACTORS, REFERENCE)),
           statistic="Within-draw change in metres, median and 5th to 95th percentiles")


def plot(rows, output):
    import matplotlib.pyplot as plt

    with plt.rc_context({"font.size": 8, "axes.titlesize": 9, "pdf.fonttype": 42,
                         "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK}):
        plot_grid(rows, output)
        plot_changes(rows, output)


def run(climate, risk, channel, output):
    rows = pd.concat([summarize_call(climate, risk, channel, index)
                      for index in range(len(CALLS))], ignore_index=True)
    rows.to_csv(output / "planning_sensitivity.csv", index=False, lineterminator="\n")
    plot(rows, output)
