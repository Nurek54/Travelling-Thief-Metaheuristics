"""wykresy przebiegu ea i sa z results/history i results/history_sa
os x = liczba ocen funkcji celu (FFE), dzieki temu EA i SA mozna porownac na jednej osi
python scripts/plot_generations.py
"""

from pathlib import Path

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
HISTORY_DIR = ROOT / "results" / "history"
HISTORY_SA_DIR = ROOT / "results" / "history_sa"
PLOTS_DIR = ROOT / "results" / "plots"
RESULTS_FILE = ROOT / "results" / "wyniki.csv"

FFE_STEP = 100  # co ile ocen liczymy srednia z uruchomien
FFE_LABEL = "liczba ocen funkcji celu (FFE)"

COLOR_BEST = "#2a78d6"
COLOR_AVG = "#eb6834"
COLOR_WORST = "#1baf7a"
COLOR_GREEDY = "#52514e"
COLOR_TEXT = "#0b0b0b"
COLOR_MUTED = "#52514e"
COLOR_GRID = "#e4e3df"
COLOR_EA = "#2a78d6"
COLOR_SA = "#eb6834"


SHORT_NAMES = {
    "berlin52_n255_uncorr-similar-weights_05": "easy1",
    "berlin52_n255_bounded-strongly-corr_05": "easy2",
    "kroA150_n745_uncorr-similar-weights_05": "medium1",
    "kroA150_n745_bounded-strongly-corr_05": "medium2",
    "a280_n1395_uncorr-similar-weights_05": "hard1",
    "a280_n1395_bounded-strongly-corr_05": "hard2",
    "kroA100_n495_uncorr-similar-weights_05": "extra",
}


def short_name(name):
    if name in SHORT_NAMES:
        return f"{SHORT_NAMES[name]} ({name})"
    return name


def find_instances(folder):
    instances = {}
    for path in sorted(folder.glob("*_run*.csv")):
        name = path.stem.rsplit("_run", 1)[0]
        instances.setdefault(name, []).append(path)
    return instances


def load_greedy_best():
    if not RESULTS_FILE.exists():
        return {}
    results = pd.read_csv(RESULTS_FILE, sep=";")
    greedy = results[results["method"] == "greedy"]
    best = {}
    for _, row in greedy.iterrows():
        name = Path(row["instance"]).stem
        best[name] = row["best"]
    return best


def thousands(value, _=None):
    return f"{value:,.0f}".replace(",", " ")


def style_axes(ax, title, xlabel, ylabel="G = zysk - czas", legend=True, title_size=11):
    ax.set_title(title, color=COLOR_TEXT, fontsize=title_size, loc="left")
    ax.set_xlabel(xlabel, color=COLOR_MUTED)
    ax.set_ylabel(ylabel, color=COLOR_MUTED)

    ax.grid(True, color=COLOR_GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color(COLOR_GRID)
    ax.tick_params(colors=COLOR_MUTED)

    # pelne liczby zamiast 1e6
    ax.yaxis.set_major_formatter(FuncFormatter(thousands))
    ax.xaxis.set_major_formatter(FuncFormatter(thousands))
    if legend:
        ax.legend(frameon=False, labelcolor=COLOR_TEXT)


def save_figure(fig, filename):
    fig.tight_layout()
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    out = PLOTS_DIR / filename
    fig.savefig(out)
    plt.close(fig)
    print(f"Zapisano {out.relative_to(ROOT)}")


def on_ffe_grid(runs, columns, cumulative_best=False):
    """kazdy run na wspolna siatke FFE: w punkcie x wartosc z ostatniego zapisu z evaluations <= x
    siatka konczy sie na najkrotszym runie, zeby nie dorabiac danych"""
    first = max(run["evaluations"].iloc[0] for run in runs)
    last = min(run["evaluations"].iloc[-1] for run in runs)
    first = int(np.ceil(first / FFE_STEP)) * FFE_STEP
    grid = np.arange(first, last + 1, FFE_STEP)
    result = {column: [] for column in columns}
    for run in runs:
        evaluations = run["evaluations"].to_numpy()
        index = np.searchsorted(evaluations, grid, side="right") - 1
        for column in columns:
            values = run[column].to_numpy(dtype=float)
            if cumulative_best:
                values = np.maximum.accumulate(values)
            row = np.where(index >= 0, values[np.clip(index, 0, None)], np.nan)
            result[column].append(row)
    return grid, {column: np.vstack(rows) for column, rows in result.items()}


def has_ffe(runs):
    return all("evaluations" in run.columns for run in runs)


def plot_instance(name, files, greedy_best):
    runs = [pd.read_csv(path, sep=";") for path in files]
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)

    if has_ffe(runs):
        grid, values = on_ffe_grid(runs, ["best", "avg", "worst"])
        x = grid
        mean = {column: np.nanmean(rows, axis=0) for column, rows in values.items()}
        xlabel = FFE_LABEL
    else:
        # stare pliki bez kolumny evaluations: os x = pokolenie
        shortest = min(len(run) for run in runs)
        all_runs = pd.concat([run.head(shortest) for run in runs])
        grouped = all_runs.groupby("generation").mean()
        x = grouped.index
        mean = {column: grouped[column] for column in ["best", "avg", "worst"]}
        xlabel = "pokolenie"

    ax.plot(x, mean["best"], color=COLOR_BEST, linewidth=2, label="najlepszy")
    ax.plot(x, mean["avg"], color=COLOR_AVG, linewidth=2, label="średni")
    ax.plot(x, mean["worst"], color=COLOR_WORST, linewidth=2, label="najgorszy")

    if name in greedy_best:
        ax.axhline(greedy_best[name], color=COLOR_GREEDY, linewidth=1.5, linestyle="--",
                   label="zachłanny (best)")

    style_axes(ax, f"EA: {short_name(name)}  (średnia z {len(files)} uruchomień)", xlabel)
    save_figure(fig, f"ea_{name}.png")


def plot_sa_instance(name, files, greedy_best):
    runs = [pd.read_csv(path, sep=";") for path in files]
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)

    if has_ffe(runs):
        grid, values = on_ffe_grid(runs, ["best", "current"])
        x = grid
        mean = {column: np.nanmean(rows, axis=0) for column, rows in values.items()}
        xlabel = FFE_LABEL
    else:
        grouped = pd.concat(runs).groupby("iteration").mean()
        x = grouped.index
        mean = {column: grouped[column] for column in ["best", "current"]}
        xlabel = "iteracja"

    # najlepszy przerywana na wierzchu bo pokrywa sie z biezacym
    ax.plot(x, mean["current"], color=COLOR_AVG, linewidth=2.5, label="bieżący")
    ax.plot(x, mean["best"], color=COLOR_BEST, linewidth=1.5, linestyle="--", label="najlepszy")

    if name in greedy_best:
        ax.axhline(greedy_best[name], color=COLOR_GREEDY, linewidth=1.5, linestyle="--",
                   label="zachłanny (best)")

    style_axes(ax, f"SA: {short_name(name)}  (średnia z {len(files)} uruchomień)", xlabel)
    save_figure(fig, f"sa_{name}.png")


def best_so_far(files):
    """srednia i std najlepszego dotad G na siatce FFE"""
    runs = [pd.read_csv(path, sep=";") for path in files]
    if not has_ffe(runs):
        return None
    grid, values = on_ffe_grid(runs, ["best"], cumulative_best=True)
    rows = values["best"]
    return grid, np.nanmean(rows, axis=0), np.nanstd(rows, axis=0)


def draw_ea_vs_sa(ax, ea, sa, greedy):
    for (grid, mean, std), color, label in [(ea, COLOR_EA, "EA"), (sa, COLOR_SA, "SA")]:
        ax.fill_between(grid, mean - std, mean + std, color=color, alpha=0.15, linewidth=0)
        ax.plot(grid, mean, color=color, linewidth=2, label=label)
    if greedy is not None:
        ax.axhline(greedy, color=COLOR_GREEDY, linewidth=1.2, linestyle="--", label="zachłanny (best)")


def plot_ea_vs_sa(ea_instances, sa_instances, greedy_best):
    names = [name for name in SHORT_NAMES if name in ea_instances and name in sa_instances]
    names += [name for name in ea_instances if name in sa_instances and name not in names]
    curves = {}
    for name in names:
        ea = best_so_far(ea_instances[name])
        sa = best_so_far(sa_instances[name])
        if ea is None or sa is None:
            print("Brak kolumny evaluations w historii, pomijam wykres EA vs SA. Uruchom ponownie program C++.")
            return
        curves[name] = (ea, sa)

        fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
        draw_ea_vs_sa(ax, ea, sa, greedy_best.get(name))
        style_axes(ax, f"EA vs SA: {short_name(name)}\nnajlepsze dotąd G, średnia ± std z {len(ea_instances[name])} uruchomień",
                   FFE_LABEL, title_size=10)
        save_figure(fig, f"ea_vs_sa_{name}.png")

    if not curves:
        return

    # wszystkie instancje na jednym rysunku
    columns = 2
    rows = (len(curves) + columns - 1) // columns
    fig, axes = plt.subplots(rows, columns, figsize=(10, 2.9 * rows), dpi=150, squeeze=False)
    for ax, (name, (ea, sa)) in zip(axes.flat, curves.items()):
        draw_ea_vs_sa(ax, ea, sa, greedy_best.get(name))
        style_axes(ax, SHORT_NAMES.get(name, name), "FFE", ylabel="G", legend=False, title_size=10)
    for ax in list(axes.flat)[len(curves):]:
        ax.axis("off")
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower right" if len(curves) % columns else "upper center",
               ncol=3, frameon=False, labelcolor=COLOR_TEXT,
               bbox_to_anchor=(0.85, 0.12) if len(curves) % columns else (0.5, 1.0))
    save_figure(fig, "ea_vs_sa__wszystkie.png")


def main():
    greedy_best = load_greedy_best()

    ea_instances = find_instances(HISTORY_DIR)
    sa_instances = find_instances(HISTORY_SA_DIR)
    if not ea_instances and not sa_instances:
        print("Brak plikow z historia. Najpierw uruchom program C++.")
        return

    for name, files in ea_instances.items():
        plot_instance(name, files, greedy_best)
    for name, files in sa_instances.items():
        plot_sa_instance(name, files, greedy_best)
    plot_ea_vs_sa(ea_instances, sa_instances, greedy_best)


if __name__ == "__main__":
    main()
