<p align="right">
  <a href="README.md"><img src="docs/flags/gb.svg" height="16" alt="English" /> English</a>
  &nbsp;|&nbsp;
  <a href="README.pl.md"><img src="docs/flags/pl.svg" height="16" alt="Polski" /> <b>Polski</b></a>
</p>

<a href="#wyniki">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/banner-pl-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/banner-pl-light.svg" />
    <img src="docs/banner-pl-light.svg" alt="Travelling Thief Problem: algorytm ewolucyjny vs symulowane wyżarzanie przy 10 000 ocen funkcji celu" width="100%" />
  </picture>
</a>

<p align="center">
  <img src="https://img.shields.io/badge/C++-20-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++20" />
  <img src="https://img.shields.io/badge/CMake-Release-064F8C?style=flat-square&logo=cmake&logoColor=white" alt="CMake" />
  <img src="https://img.shields.io/badge/Python-wykresy%20i%20tabele-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/problem-TTP1-A78BFA?style=flat-square" alt="TTP1" />
  <img src="https://img.shields.io/badge/bud%C5%BCet-10%20000%20FFE-F59E0B?style=flat-square" alt="10 000 FFE" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencja-MIT-22C55E?style=flat-square" alt="Licencja MIT" /></a>
</p>

<p align="center">
  <a href="#wyniki"><b>Wyniki</b></a> &nbsp;·&nbsp;
  <a href="#metody"><b>Metody</b></a> &nbsp;·&nbsp;
  <a href="#strojenie-parametr%C3%B3w"><b>Strojenie</b></a> &nbsp;·&nbsp;
  <a href="#uruchomienie"><b>Uruchomienie</b></a> &nbsp;·&nbsp;
  <a href="#struktura-projektu"><b>Struktura</b></a>
</p>

---

## O projekcie

**Problem mobilnego złodzieja (Travelling Thief Problem, TTP1)** łączy dwa klasyczne problemy: komiwojażera i plecakowy 0-1. Złodziej odwiedza każde miasto dokładnie raz i po drodze kradnie przedmioty, ale im cięższy plecak, tym wolniej jedzie. Celem jest maksymalizacja

$$G = \text{zysk ze skradzionych przedmiotów} - \text{czas podróży}$$

(koszt wynajmu plecaka jest wczytywany z pliku, ale pomijany, zgodnie z treścią zadania).

Metaheurystyki szukają **kolejności miast**. Plan przedmiotów dla każdej trasy wyznacza ta sama heurystyka pakowania, więc wszystkie metody są porównywane na równych zasadach.

To **Projekt 0** z kursu *Algorytmy optymalizacji inspirowane naturą* (AOIN) na Politechnice Wrocławskiej. Pełne sprawozdanie jest w [`docs/AOIN_Projekt_0_Grzegorz_Sienkiewicz_272868.pdf`](docs/AOIN_Projekt_0_Grzegorz_Sienkiewicz_272868.pdf).

## W skrócie

- ⚖️ **Równy budżet:** metoda losowa, EA i SA mają **dokładnie 10 000 ocen funkcji celu (FFE)** na uruchomienie, liczonych licznikiem w funkcji oceny.
- 🔬 **Dwuetapowe strojenie na 4 instancjach:** dla każdego parametru pokazane jest optimum i **od kiedy wynik się pogarsza**.
- 📈 **Rozmiar populacji a budżet:** `pop_size` zbadany przy 10 000, 30 000 i 100 000 FFE.
- 🆚 **EA i SA na wspólnej osi FFE:** która metoda prowadzi w którym momencie przebiegu.
- 🏆 **Wynik:** dostrojony EA ma najlepszą średnią na **7 z 7 instancji**, od **+1,0% do +12,2%** powyżej najlepszej trasy zachłannej.

## Wyniki

Średnie $G$ z 10 uruchomień (ziarna 1000–1009), 10 000 FFE na uruchomienie. Zachłanny to najlepsza z $n$ tras najbliższego sąsiada.

| Instancja | Zachłanny (best) | SA dostrojone (avg) | **EA dostrojony (avg)** | EA wobec zachłannego |
|---|---:|---:|---:|---:|
| easy1 | 58 572 | 64 842 | **65 740** | +12,2% |
| easy2 | 122 452 | 131 230 | **132 004** | +7,8% |
| medium1 | 167 631 | 168 603 | **172 288** | +2,8% |
| medium2 | 350 338 | 352 119 | **355 518** | +1,5% |
| hard1 | 446 832 | 454 437 | **457 117** | +2,3% |
| hard2 | 745 530 | 750 762 | **753 350** | +1,0% |
| extra | 99 741 | 104 719 | **107 101** | +7,4% |

Dostrojony EA ma też mniejsze odchylenie standardowe niż SA na 6 z 7 instancji. Pełne tabele (best, worst, avg, std, czas) są w [`results/tabela.md`](results/tabela.md).

<p align="center">
  <img src="results/plots/ea_vs_sa__wszystkie.png" width="90%" alt="EA i SA na wspólnej osi FFE" />
  <br>
  <sub>Najlepsze dotąd G w funkcji liczby FFE, średnia ± std z 10 uruchomień. SA prowadzi tylko na początku na easy1 i easy2, na pozostałych 5 instancjach EA prowadzi od początku do końca.</sub>
</p>

## Metody

| Metoda | Jak działa |
|---|---|
| 🎲 **Losowa** | 10 000 losowych tras, zapamiętywana najlepsza |
| 🧲 **Zachłanna** | trasa najbliższego sąsiada z każdego z $n$ miast startowych |
| 🧬 **Algorytm ewolucyjny** | selekcja turniejowa lub ruletka, krzyżowanie OX lub PMX, mutacja inwersja lub swap, elitaryzm, opcjonalnie trasy zachłanne w populacji startowej |
| 🔥 **Symulowane wyżarzanie** | jeden ruch na iterację (inwersja lub swap), akceptacja Metropolisa $e^{\Delta/T}$, chłodzenie geometryczne, stałe lub automatyczne $T_0$ |

**Heurystyka pakowania.** Przedmioty są sortowane według `zysk / (waga × droga do końca trasy)` i dokładane, dopóki mieszczą się w plecaku. W mieście startowym złodziej nie zbiera przedmiotów.

**Liczenie FFE.** EA ocenia ponownie tylko dzieci zmienione przez krzyżowanie lub mutację. Osobniki elitarne i niezmienione kopie zachowują swoją ocenę i nie zużywają budżetu. Limit jest sprawdzany przed każdą oceną, więc uruchomienie kończy się dokładnie na 10 000.

### Konfiguracje końcowe

| | Konfiguracja | Zmienione przez strojenie |
|---|---|---|
| **EA** | `pop 100` · OX `Px 0,7` · inwersja `Pm 0,5` · turniej `5` · elitaryzm `1` · **100% tras zachłannych na starcie** | `Pm`, inicjalizacja |
| **SA** | `T0 10` · `α 0,999` · inwersja · **start zachłanny** | `T0`, start |

## Strojenie parametrów

1. **Etap 1:** jeden parametr naraz względem parametrów z treści, na easy1, medium1, hard1 i extra.
2. **Etap 2:** najlepsze ustawienia z etapu 1 dokładane po kolei, z populacją startową z tras zachłannych.
3. **Kryterium pogorszenia:** średnia spada o więcej niż jedno odchylenie standardowe najlepszej wartości.

Każde uruchomienie w obu etapach miało ten sam budżet 10 000 FFE.

<p align="center">
  <img src="results/tuning/plots/ea_pop_budzet__wszystkie.png" width="85%" alt="Rozmiar populacji przy 10k, 30k i 100k FFE" />
  <br>
  <sub>Rozmiar populacji EA przy 10 000, 30 000 i 100 000 FFE (skala log.). Przy większym budżecie optimum przesuwa się w stronę większej populacji.</sub>
</p>

<details>
<summary><b>Podsumowanie etapu 1</b></summary>

<br>

| Parametr | Najlepszy zakres | Pogorszenie od |
|---|---|---|
| `pop_size` (10k FFE) | 50–200 | 100–500 (za mało pokoleń) |
| `Pm` inwersja | 0,3–0,5 | 0,7 |
| `Pm` swap (na gen) | 0,001–0,01 | 0,01–0,02 |
| `Px` | 0 (przy domyślnym `Pm 0,1`) | wyższe wartości: kopie nie zużywają FFE, więc `Px 0` daje ok. 1 000 pokoleń zamiast 140 |
| `Tour` | zależy od instancji (2–100) | zależy od instancji |
| Elitaryzm | mały wpływ, na hard1 0–50 w granicach std | |
| Trasy zachłanne | 100% (już 5% bije algorytm zachłanny) | |
| `α` (SA) | 0,995–0,998 | zależy od instancji, najgorsze 0,9999 |
| `T0` (SA, start zachłanny) | 0,1–10 | 100 na hard1, wyraźnie od 1 000 |

Po starcie zachłannym i z `Pm 0,5` przewaga `Px 0` znika (różnice w granicach std), więc końcowy EA zostaje przy `Px 0,7`. Operatory: inwersja lepsza od swapu na 3 z 4 instancji, OX lepszy od PMX, turniej wyraźnie lepszy od ruletki.

</details>

## Instancje

| Alias | Plik | Miasta | Przedmioty | Typ plecaka |
|---|---|---:|---:|---|
| easy1 | `berlin52_n255_uncorr-similar-weights_05` | 52 | 255 | nieskorelowany, podobne wagi |
| easy2 | `berlin52_n255_bounded-strongly-corr_05` | 52 | 255 | ograniczony, silnie skorelowany |
| medium1 | `kroA150_n745_uncorr-similar-weights_05` | 150 | 745 | nieskorelowany, podobne wagi |
| medium2 | `kroA150_n745_bounded-strongly-corr_05` | 150 | 745 | ograniczony, silnie skorelowany |
| hard1 | `a280_n1395_uncorr-similar-weights_05` | 280 | 1395 | nieskorelowany, podobne wagi |
| hard2 | `a280_n1395_bounded-strongly-corr_05` | 280 | 1395 | ograniczony, silnie skorelowany |
| extra | `kroA100_n495_uncorr-similar-weights_05` | 100 | 495 | nieskorelowany, podobne wagi |

## Uruchomienie

**Wymagania:** kompilator C++20 (GCC / MinGW albo MSVC), CMake, Python 3.

```bash
# budowanie (Release, -O3)
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build

# pełne porównanie wszystkich metod na 7 instancjach (ok. 1 min)
./build/Travelling_Thief_Metaheuristics

# wykresy i tabele
pip install -r scripts/requirements.txt
python scripts/plot_generations.py   # results/plots: EA, SA oraz EA vs SA na osi FFE
python scripts/make_table.py         # results/tabela.md, results/tabela.csv
```

> [!NOTE]
> Uruchomienie programu **bez argumentów** nadpisuje `results/wyniki.csv` i historie przebiegów. W CLionie używaj profilu **Release**, plik wykonywalny jest wtedy w `cmake-build-release/`.

<details>
<summary><b>Pojedynczy eksperyment z linii poleceń</b></summary>

<br>

Z argumentami program uruchamia jedną metodę na jednej instancji i **dopisuje** wynik do pliku CSV w `results/`.

```bash
# dostrojony EA
Travelling_Thief_Metaheuristics --method ea --pm 0.5 --greedy-init 1 --out demo.csv

# dostrojone SA
Travelling_Thief_Metaheuristics --method sa --t0 10 --greedy-start 1 --out demo.csv

# wszystkie opcje
Travelling_Thief_Metaheuristics --help
```

| Opcja | Znaczenie |
|---|---|
| `--method` | `random` · `greedy` · `ea` · `sa` |
| `--instance` | ścieżka względem `data/` (domyślnie extra) |
| `--runs`, `--seed` | liczba uruchomień i pierwsze ziarno (domyślnie 10 i 42) |
| `--max-evals` | limit FFE (domyślnie 10 000) |
| `--pop` `--px` `--pm` `--tour` `--elite` | parametry EA |
| `--sel` `--cross` `--mut` | `tournament`/`roulette`, `ox`/`pmx`, `swap`/`inversion` |
| `--greedy-init` | udział tras zachłannych w populacji startowej (0–1) |
| `--t0` `--accept` `--cooling` `--move` `--greedy-start` | parametry SA (`--t0 0` = automatyczne) |
| `--packing` | `simple` · `smart` |

</details>

<details>
<summary><b>Powtórzenie strojenia</b></summary>

<br>

```bash
python scripts/run_experiments.py                    # lista eksperymentów
python scripts/run_experiments_parallel.py --wszystko   # cały etap 1 na 4 instancjach
python scripts/run_experiments_parallel.py ea_kombinacje sa_kombinacje --on easy1 medium1 hard1 extra   # etap 2
python scripts/run_experiments_parallel.py ea_pop ea_pop_30k ea_pop_100k --on easy1 medium1 hard1 extra   # pop_size a budżet
python scripts/plot_parameters.py                    # wykresy i tabele w results/tuning/
```

Czasy mierzone przy liczeniu równoległym są niewiarygodne, dlatego czasy w sprawozdaniu pochodzą tylko z pełnego porównania.

</details>

## Struktura projektu

```
travelling_thief_metaheuristics/
├── main.cpp                 # start: testy + pełne porównanie albo pojedynczy eksperyment
├── include/ttp/             # nagłówki
│   ├── operators/           # selekcja, krzyżowanie, mutacja
│   └── solvers/             # losowy, zachłanny, EA, SA
├── src/                     # implementacja (loader, ocena, pakowanie, eksperymenty, CLI)
├── data/                    # instancje .ttp: easy / medium / hard / extra
├── scripts/                 # Python: eksperymenty, wykresy, tabele
├── results/                 # wyniki CSV, historie przebiegów, wykresy, strojenie
└── tests/                   # mała instancja do ręcznego sprawdzenia funkcji celu
```

## Wnioski

- **Najważniejsza jest inicjalizacja.** Trasy zachłanne w populacji startowej dają największy zysk. Nawet przy 100 000 FFE EA ze startu losowego nie przebija trasy zachłannej na medium1, hard1 i extra, a dostrojony EA robi to przy 10 000.
- **Przy stałym budżecie FFE rozmiar populacji to liczba pokoleń.** Duża populacja dostaje za mało pokoleń, więc najlepszy `pop_size` rośnie razem z budżetem.
- **EA i SA kończą blisko siebie,** ale EA poprawia wynik dłużej, a SA większość postępu robi w pierwszych 2 000 FFE.

## Licencja

Projekt na [licencji MIT](LICENSE).

---

<p align="center">
  Autor: <a href="https://github.com/Nurek54"><b>Grzegorz Sienkiewicz</b></a> · Informatyka Techniczna (Uczenie maszyn), Politechnika Wrocławska
</p>

