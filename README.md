<p align="right">
  <a href="README.md"><img src="docs/flags/gb.svg" height="16" alt="English" /> <b>English</b></a>
  &nbsp;|&nbsp;
  <a href="README.pl.md"><img src="docs/flags/pl.svg" height="16" alt="Polski" /> Polski</a>
</p>

<a href="#results">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/banner-en-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/banner-en-light.svg" />
    <img src="docs/banner-en-light.svg" alt="Travelling Thief Problem: evolutionary algorithm vs simulated annealing at 10 000 fitness evaluations" width="100%" />
  </picture>
</a>

<p align="center">
  <img src="https://img.shields.io/badge/C++-20-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++20" />
  <img src="https://img.shields.io/badge/CMake-Release-064F8C?style=flat-square&logo=cmake&logoColor=white" alt="CMake" />
  <img src="https://img.shields.io/badge/Python-plots%20%26%20tables-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/problem-TTP1-A78BFA?style=flat-square" alt="TTP1" />
  <img src="https://img.shields.io/badge/budget-10%20000%20FFE-F59E0B?style=flat-square" alt="10 000 FFE" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22C55E?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#results"><b>Results</b></a> &nbsp;·&nbsp;
  <a href="#methods"><b>Methods</b></a> &nbsp;·&nbsp;
  <a href="#parameter-tuning"><b>Tuning</b></a> &nbsp;·&nbsp;
  <a href="#getting-started"><b>Getting started</b></a> &nbsp;·&nbsp;
  <a href="#project-structure"><b>Structure</b></a>
</p>

---

## About

The **Travelling Thief Problem (TTP1)** joins two classic problems: the travelling salesman and the 0-1 knapsack. A thief visits every city exactly once and steals items on the way, but the heavier the knapsack, the slower he travels. The goal is to maximise

$$G = \text{total profit of stolen items} - \text{total travel time}$$

(the knapsack renting rate is read from the file but ignored, as required by the assignment).

The metaheuristics search for the **order of cities**. The item plan for every route is built by the same packing heuristic, so all methods are compared on equal terms.

This is **Project 0** of the course *Nature-Inspired Optimisation Algorithms* (AOIN) at Wrocław University of Science and Technology. The full report (in Polish) is in [`docs/AOIN_Projekt_0_Grzegorz_Sienkiewicz_272868.pdf`](docs/AOIN_Projekt_0_Grzegorz_Sienkiewicz_272868.pdf).

## Highlights

- ⚖️ **Fair budget:** random search, EA and SA all get **exactly 10 000 fitness function evaluations (FFE)** per run, counted inside the evaluator.
- 🔬 **Two-stage tuning on 4 instances:** for every parameter the study shows the best value and **where it starts to hurt**.
- 📈 **Population size vs budget:** `pop_size` studied at 10 000, 30 000 and 100 000 FFE.
- 🆚 **EA vs SA on a common FFE axis:** who leads at which point of the run.
- 🏆 **Result:** the tuned EA has the best average on **7 of 7 instances**, from **+1.0% to +12.2%** above the best greedy tour.

## Results

Average $G$ over 10 runs (seeds 1000 to 1009), 10 000 FFE per run. Greedy is the best of $n$ nearest-neighbour tours.

| Instance | Greedy (best) | SA tuned (avg) | **EA tuned (avg)** | EA vs greedy |
|---|---:|---:|---:|---:|
| easy1 | 58,572 | 64,842 | **65,740** | +12.2% |
| easy2 | 122,452 | 131,230 | **132,004** | +7.8% |
| medium1 | 167,631 | 168,603 | **172,288** | +2.8% |
| medium2 | 350,338 | 352,119 | **355,518** | +1.5% |
| hard1 | 446,832 | 454,437 | **457,117** | +2.3% |
| hard2 | 745,530 | 750,762 | **753,350** | +1.0% |
| extra | 99,741 | 104,719 | **107,101** | +7.4% |

The tuned EA also has a lower standard deviation than SA on 6 of 7 instances. Full tables (best, worst, avg, std, time) are in [`results/tabela.md`](results/tabela.md).

<p align="center">
  <img src="results/plots/ea_vs_sa__wszystkie.png" width="90%" alt="EA vs SA on a common FFE axis" />
  <br>
  <sub>Best-so-far G against the number of FFE, mean ± std of 10 runs (plot labels in Polish). SA leads only early on easy1 and easy2; on the other 5 instances EA leads from start to finish.</sub>
</p>

## Methods

| Method | How it works |
|---|---|
| 🎲 **Random search** | 10 000 random routes, the best one is kept |
| 🧲 **Greedy** | nearest-neighbour tour from each of the $n$ start cities |
| 🧬 **Evolutionary Algorithm** | tournament or roulette selection, OX or PMX crossover, inversion or swap mutation, elitism, optional greedy seeding of the initial population |
| 🔥 **Simulated Annealing** | one move per iteration (inversion or swap), Metropolis acceptance $e^{\Delta/T}$, geometric cooling, fixed or automatic $T_0$ |

**Packing heuristic.** Items are ranked by `profit / (weight × distance left to the end of the route)` and added while they fit. The thief does not collect items in the start city.

**Counting FFE.** The EA re-evaluates only children that were changed by crossover or mutation. Elite individuals and unchanged copies keep their fitness and do not use the budget. The limit is checked before every evaluation, so a run stops at exactly 10 000.

### Final configurations

| | Configuration | Changed by tuning |
|---|---|---|
| **EA** | `pop 100` · OX `Px 0.7` · inversion `Pm 0.5` · tournament `5` · elitism `1` · **100% greedy initial population** | `Pm`, initialisation |
| **SA** | `T0 10` · `α 0.999` · inversion · **greedy start** | `T0`, start |

## Parameter tuning

1. **Stage 1:** one parameter at a time, starting from the assignment defaults, on easy1, medium1, hard1 and extra.
2. **Stage 2:** the best settings from stage 1 combined step by step, starting from a greedy initial population.
3. **"Worse" criterion:** the average drops by more than one standard deviation of the best value.

Every run in both stages used the same 10 000 FFE budget.

<p align="center">
  <img src="results/tuning/plots/ea_pop_budzet__wszystkie.png" width="85%" alt="Population size at 10k, 30k and 100k FFE" />
  <br>
  <sub>EA population size at 10 000, 30 000 and 100 000 FFE (log scale, plot labels in Polish). With a bigger budget the optimum moves towards larger populations.</sub>
</p>

<details>
<summary><b>Stage 1 summary</b></summary>

<br>

| Parameter | Best range | Gets worse from |
|---|---|---|
| `pop_size` (10k FFE) | 50 to 200 | 100 to 500 (too few generations) |
| `Pm` inversion | 0.3 to 0.5 | 0.7 |
| `Pm` swap (per gene) | 0.001 to 0.01 | 0.01 to 0.02 |
| `Px` | 0 (with the default `Pm 0.1`) | higher values: copies cost no FFE, so `Px 0` gives about 1 000 generations instead of 140 |
| `Tour` | instance-dependent (2 to 100) | instance-dependent |
| Elitism | small effect, 0 to 50 within std on hard1 | |
| Greedy seeding | 100% (5% already beats greedy) | |
| `α` (SA) | 0.995 to 0.998 | instance-dependent, 0.9999 worst |
| `T0` (SA, greedy start) | 0.1 to 10 | 100 on hard1, 1 000+ clearly |

After greedy seeding and `Pm 0.5` the advantage of `Px 0` disappears (differences within std), so the final EA keeps `Px 0.7`. Operators: inversion beats swap on 3 of 4 instances, OX beats PMX, tournament clearly beats roulette.

</details>

## Instances

| Alias | File | Cities | Items | Knapsack type |
|---|---|---:|---:|---|
| easy1 | `berlin52_n255_uncorr-similar-weights_05` | 52 | 255 | uncorrelated, similar weights |
| easy2 | `berlin52_n255_bounded-strongly-corr_05` | 52 | 255 | bounded strongly correlated |
| medium1 | `kroA150_n745_uncorr-similar-weights_05` | 150 | 745 | uncorrelated, similar weights |
| medium2 | `kroA150_n745_bounded-strongly-corr_05` | 150 | 745 | bounded strongly correlated |
| hard1 | `a280_n1395_uncorr-similar-weights_05` | 280 | 1395 | uncorrelated, similar weights |
| hard2 | `a280_n1395_bounded-strongly-corr_05` | 280 | 1395 | bounded strongly correlated |
| extra | `kroA100_n495_uncorr-similar-weights_05` | 100 | 495 | uncorrelated, similar weights |

## Getting started

**Requirements:** a C++20 compiler (GCC / MinGW or MSVC), CMake, Python 3.

```bash
# build (Release, -O3)
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build

# full comparison of all methods on 7 instances (about 1 min)
./build/Travelling_Thief_Metaheuristics

# plots and tables
pip install -r scripts/requirements.txt
python scripts/plot_generations.py   # results/plots: EA, SA and EA vs SA on the FFE axis
python scripts/make_table.py         # results/tabela.md, results/tabela.csv
```

> [!NOTE]
> Running the program **without arguments** overwrites `results/wyniki.csv` and the run histories. In CLion use the **Release** profile, the executable is then in `cmake-build-release/`.

<details>
<summary><b>Single experiment from the command line</b></summary>

<br>

With arguments the program runs one method on one instance and **appends** the result to a CSV file in `results/`.

```bash
# tuned EA
Travelling_Thief_Metaheuristics --method ea --pm 0.5 --greedy-init 1 --out demo.csv

# tuned SA
Travelling_Thief_Metaheuristics --method sa --t0 10 --greedy-start 1 --out demo.csv

# all options
Travelling_Thief_Metaheuristics --help
```

| Option | Meaning |
|---|---|
| `--method` | `random` · `greedy` · `ea` · `sa` |
| `--instance` | path relative to `data/` (default: extra) |
| `--runs`, `--seed` | number of runs and the first seed (defaults 10 and 42) |
| `--max-evals` | FFE limit (default 10 000) |
| `--pop` `--px` `--pm` `--tour` `--elite` | EA parameters |
| `--sel` `--cross` `--mut` | `tournament`/`roulette`, `ox`/`pmx`, `swap`/`inversion` |
| `--greedy-init` | share of greedy tours in the initial population (0 to 1) |
| `--t0` `--accept` `--cooling` `--move` `--greedy-start` | SA parameters (`--t0 0` = automatic) |
| `--packing` | `simple` · `smart` |

</details>

<details>
<summary><b>Reproducing the tuning</b></summary>

<br>

```bash
python scripts/run_experiments.py                    # list of experiments
python scripts/run_experiments_parallel.py --wszystko   # whole stage 1 on 4 instances
python scripts/run_experiments_parallel.py ea_kombinacje sa_kombinacje --on easy1 medium1 hard1 extra   # stage 2
python scripts/run_experiments_parallel.py ea_pop ea_pop_30k ea_pop_100k --on easy1 medium1 hard1 extra   # pop_size vs budget
python scripts/plot_parameters.py                    # plots and tables in results/tuning/
```

Run times measured in parallel are not reliable, so the times in the report come from the full comparison only.

</details>

## Project structure

```
travelling_thief_metaheuristics/
├── main.cpp                 # entry point: tests + full comparison, or a single experiment
├── include/ttp/             # headers
│   ├── operators/           # selection, crossover, mutation
│   └── solvers/             # random, greedy, EA, SA
├── src/                     # implementation (loader, evaluator, packing, experiments, CLI)
├── data/                    # .ttp instances: easy / medium / hard / extra
├── scripts/                 # Python: experiments, plots, tables
├── results/                 # CSV results, run histories, plots, tuning
└── tests/                   # tiny instance for checking the objective function by hand
```

## Takeaways

- **Initialisation matters most.** Greedy seeding gives the biggest gain. Even with 100 000 FFE, an EA started from random routes does not beat the greedy tour on medium1, hard1 and extra, while the tuned EA does it with 10 000.
- **With a fixed FFE budget, population size means number of generations.** Large populations get too few generations, so the best `pop_size` grows with the budget.
- **EA and SA end up close,** but EA keeps improving for longer, while SA gains most of its progress in the first 2 000 FFE.

## License

Released under the [MIT License](LICENSE).

---

<p align="center">
  Made by <a href="https://github.com/Nurek54"><b>Grzegorz Sienkiewicz</b></a> · M.Sc. Computer Engineering (Machine Learning) @ Wrocław University of Science and Technology
</p>

