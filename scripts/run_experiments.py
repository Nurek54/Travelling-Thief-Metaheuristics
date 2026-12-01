"""eksperymenty do strojenia

python scripts/run_experiments.py                           lista eksperymentow
python scripts/run_experiments.py ea_pm_swap                jeden na extra
python scripts/run_experiments.py ea_pop sa_cooling         kilka
python scripts/run_experiments.py all                       wszystkie
python scripts/run_experiments.py ea_tour --on easy1 hard1  na wybranych instancjach
python scripts/run_experiments.py ea_tour --on all          na wszystkich 7
"""

import os
import subprocess
import sys
from pathlib import Path

import pandas as pd

import plot_parameters

ROOT = Path(__file__).resolve().parent.parent
TUNING_DIR = ROOT / "results" / "tuning"

INSTANCES = {
    "easy1": "easy/berlin52_n255_uncorr-similar-weights_05.ttp",
    "easy2": "easy/berlin52_n255_bounded-strongly-corr_05.ttp",
    "medium1": "medium/kroA150_n745_uncorr-similar-weights_05.ttp",
    "medium2": "medium/kroA150_n745_bounded-strongly-corr_05.ttp",
    "hard1": "hard/a280_n1395_uncorr-similar-weights_05.ttp",
    "hard2": "hard/a280_n1395_bounded-strongly-corr_05.ttp",
    "extra": "extra/kroA100_n495_uncorr-similar-weights_05.ttp",
}
DEFAULT_INSTANCE = "extra"
RUNS = 10

# wszystkie badania na tym samym limicie 10 000 ocen funkcji celu (domyslny --max-evals)
# baza: parametry z tresci (Config.h), zmieniamy jeden parametr naraz
# zakresy szersze, zeby bylo widac, od kiedy parametr pogarsza wynik

# baza do 2 etapu: najwiekszy efekt z etapu 1 (start zachlanny)
EA_TUNED = {"greedy-init": 1.0}
SA_TUNED = {"greedy-start": 1}

# rozmiary populacji do badania pop_size przy roznych limitach ocen
POP_VALUES = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000]

# nazwa: (metoda, parametr, wartosci, stale parametry)
EXPERIMENTS = {
    # etap 1: EA
    "ea_pop":          ("ea", "pop", POP_VALUES, {}),
    # pop_size przy wiekszym limicie ocen (10k to ea_pop)
    "ea_pop_30k":      ("ea", "pop", POP_VALUES, {"max-evals": 30000}),
    "ea_pop_100k":     ("ea", "pop", POP_VALUES, {"max-evals": 100000}),
    "ea_px":           ("ea", "px", [0.0, 0.2, 0.4, 0.6, 0.7, 0.8, 0.9, 1.0], {}),
    "ea_pm_inversion": ("ea", "pm", [0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0], {"mut": "inversion"}),
    "ea_pm_swap":      ("ea", "pm", [0.0, 0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05], {"mut": "swap"}),
    "ea_tour":         ("ea", "tour", [1, 2, 3, 5, 10, 20, 50, 100], {}),
    "ea_elite":        ("ea", "elite", [0, 1, 2, 5, 10, 20, 50], {}),
    "ea_greedy_init":  ("ea", "greedy-init", [0.0, 0.05, 0.1, 0.25, 0.5, 0.75, 1.0], {}),
    "ea_sel":          ("ea", "sel", ["tournament", "roulette"], {}),
    "ea_cross":        ("ea", "cross", ["ox", "pmx"], {}),
    "ea_packing":      ("ea", "packing", ["simple", "smart"], {}),
    "greedy_packing":  ("greedy", "packing", ["simple", "smart"], {}),
    # etap 1: SA
    "sa_cooling":      ("sa", "cooling", [0.99, 0.995, 0.998, 0.999, 0.9993, 0.9995, 0.9998, 0.9999], {}),
    "sa_accept":       ("sa", "accept", [0.05, 0.1, 0.3, 0.5, 0.7, 0.9], {}),
    "sa_move":         ("sa", "move", ["swap", "inversion"], {}),
    "sa_greedy_start": ("sa", "greedy-start", [0, 1], {}),
    # t0 = 0 to auto, przy starcie zachlannym
    "sa_t0":           ("sa", "t0", [0, 0.1, 1, 10, 100, 1000, 10000], SA_TUNED),
    # etap 2: najlepsze ustawienia z etapu 1 laczone po kolei
    # baza: parametry z tresci + 100% tras zachlannych (EA) albo start zachlanny (SA)
    "ea_kombinacje":   ("ea", "konfiguracja", [
        {"label": "bazowa"},
        {"label": "+Pm=0.5", "pm": 0.5},
        {"label": "+Pm=0.5 Px=1", "pm": 0.5, "px": 1.0},
        {"label": "+Pm=0.5 Px=0", "pm": 0.5, "px": 0.0},
        {"label": "+Pm=0.5 Px=0 pop=50", "pm": 0.5, "px": 0.0, "pop": 50},
        {"label": "+Pm=0.5 Px=0 pop=50 Tour=10", "pm": 0.5, "px": 0.0, "pop": 50, "tour": 10},
        {"label": "+Pm=0.5 Px=0 pop=50 Tour=10 elite=5", "pm": 0.5, "px": 0.0, "pop": 50, "tour": 10, "elite": 5},
        {"label": "+Pm=0.5 Px=1 pop=50 Tour=10 elite=5", "pm": 0.5, "px": 1.0, "pop": 50, "tour": 10, "elite": 5},
        {"label": "+Pm=0.5 Px=1 Tour=10 elite=5", "pm": 0.5, "px": 1.0, "tour": 10, "elite": 5},
        {"label": "+Pm=1 Px=0 pop=50 Tour=10", "pm": 1.0, "px": 0.0, "pop": 50, "tour": 10},
    ], EA_TUNED),
    "sa_kombinacje":   ("sa", "konfiguracja", [
        {"label": "bazowa"},
        {"label": "T0=10", "t0": 10},
        {"label": "T0=10 a=0.995", "t0": 10, "cooling": 0.995},
        {"label": "T0=10 a=0.998", "t0": 10, "cooling": 0.998},
        {"label": "T0=1 a=0.998", "t0": 1, "cooling": 0.998},
        {"label": "T0=10 a=0.998 swap", "t0": 10, "cooling": 0.998, "move": "swap"},
        {"label": "auto p0=0.05", "accept": 0.05},
        {"label": "auto p0=0.05 a=0.995", "accept": 0.05, "cooling": 0.995},
    ], SA_TUNED),
}


def find_executable():
    names = ["Travelling_Thief_Metaheuristics.exe", "Travelling_Thief_Metaheuristics"]
    folders = ["cmake-build-release", "cmake-build-debug"]
    for folder in folders:
        for name in names:
            path = ROOT / folder / name
            if path.exists():
                if folder == "cmake-build-debug":
                    print("UWAGA: uzywam wersji Debug, bedzie wolno. Zbuduj profil Release w CLion.\n")
                return path
    print("Nie znaleziono programu. Zbuduj projekt w CLion (profil Release).")
    sys.exit(1)


def program_environment(exe):
    env = os.environ.copy()
    cache = exe.parent / "CMakeCache.txt"
    if cache.exists():
        for line in cache.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("CMAKE_CXX_COMPILER:"):
                compiler_dir = str(Path(line.split("=", 1)[1]).parent)
                env["PATH"] = compiler_dir + os.pathsep + env.get("PATH", "")
                break
    return env


def run_program(exe, arguments):
    command = [str(exe)] + [str(a) for a in arguments]
    completed = subprocess.run(command, capture_output=True, text=True, env=program_environment(exe))
    print(completed.stdout, end="")
    if completed.returncode != 0:
        print(completed.stderr)
        print(f"Program zakonczyl sie bledem (kod {completed.returncode}), przerywam.")
        if completed.returncode in (3221225781, -1073741515):
            print("Ten kod oznacza brak bibliotek DLL. Przebuduj projekt w CLion (Reload CMake + Build).")
        sys.exit(1)


def greedy_reference(exe, instance):
    path = TUNING_DIR / "greedy_reference.csv"
    if path.exists():
        path.unlink()
    run_program(exe, ["--method", "greedy", "--instance", INSTANCES[instance], "--out", path, "--label", "greedy"])
    return pd.read_csv(path, sep=";")["best"].iloc[0]


def run_experiment(exe, name, instance, greedy_best):
    method, param, values, extra = EXPERIMENTS[name]
    out = TUNING_DIR / f"{name}__{instance}.csv"
    if out.exists():
        out.unlink()

    print(f"\n=== {name} na {instance}: {method}, zmieniamy {param} ===")
    for value in values:
        arguments = ["--method", method, "--instance", INSTANCES[instance], "--runs", RUNS, "--out", out]
        for key, extra_value in extra.items():
            arguments += ["--" + key, extra_value]

        if isinstance(value, dict):
            options = {k: v for k, v in value.items() if k != "label"}
            for key, v in options.items():
                arguments += ["--" + key, v]
            label = value.get("label", "x".join(str(v) for v in options.values()))
        else:
            arguments += ["--" + param, value]
            label = value
        arguments += ["--label", label]

        run_program(exe, arguments)

    print_summary(out)


def print_summary(csv_path):
    data = pd.read_csv(csv_path, sep=";")
    print(data[["label", "avg", "std", "best", "evaluations", "time_ms"]].to_string(index=False))


def main():
    arguments = sys.argv[1:]

    names = []
    instances = [DEFAULT_INSTANCE]
    if "--on" in arguments:
        position = arguments.index("--on")
        names = arguments[:position]
        instances = arguments[position + 1:]
    else:
        names = arguments

    if not names:
        print(__doc__)
        print("Dostepne eksperymenty:")
        for name, (method, param, values, extra) in EXPERIMENTS.items():
            print(f"  {name:18} {method:6} {param}: {values} {extra if extra else ''}")
        print("\nInstancje (do --on):")
        for short, path in INSTANCES.items():
            print(f"  {short:8} {path}")
        return

    if names == ["all"]:
        names = list(EXPERIMENTS.keys())
    if instances == ["all"]:
        instances = list(INSTANCES.keys())

    for name in names:
        if name not in EXPERIMENTS:
            print(f"Nieznany eksperyment: {name}")
            return
    for instance in instances:
        if instance not in INSTANCES:
            print(f"Nieznana instancja: {instance} (dozwolone: {', '.join(INSTANCES)} albo all)")
            return

    exe = find_executable()
    TUNING_DIR.mkdir(parents=True, exist_ok=True)

    for instance in instances:
        greedy_best = greedy_reference(exe, instance)
        for name in names:
            run_experiment(exe, name, instance, greedy_best)

    print("\n=== Wykresy i tabele ===")
    plot_parameters.main()


if __name__ == "__main__":
    main()
