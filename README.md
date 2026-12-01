# Travelling_Thief_Metaheuristics

Metaheurystyki (losowa, zachłanna, EA, SA/TS) dla Travelling Thief Problem (TTP1).
C++ (algorytmy) + Python (wykresy, tabele).

## Postęp realizacji

### Część 1
- [x] Zapoznanie się z problemem
- [x] Implementacja loadera
- [x] Implementacja losowego osobnika TTP
- [x] Implementacja funkcji f(x)
- [x] Implementacja algorytmu zachłannego

### Część 2
- [x] Implementacja operatorów mutacji i krzyżowania
- [x] Implementacja selekcji i zarządzania populacją w algorytmie ewolucyjnym
- [x] Implementacja narzędzi logowania → wykresy
- [x] Implementacja innej metaheurystyki (SA lub TS)
- [x] Wstępne strojenie metaheurystyk
- [x] Badanie wpływu wartości parametrów na skuteczność/efektywność algorytmu genetycznego
- [x] Przygotowanie sprawozdania: tabelki, wykresy, wnioski

## Uruchomienie
1. Zbuduj i uruchom program C++ (najlepiej w profilu **Release**, ok. 1 min). Porównuje losowy, zachłanny, EA i SA (parametry z treści i dostrojone) na 7 instancjach. Losowy, EA i SA mają ten sam limit: dokładnie 10 000 ocen funkcji celu (FFE), liczonych licznikiem w funkcji oceny. Zapisuje:
   - `results/wyniki.csv`: best/worst/avg/std dla każdej metody i instancji,
   - `results/history/<instancja>_runXX.csv`: przebieg EA (`generation;evaluations;best;avg;worst`),
   - `results/history_sa/<instancja>_runXX.csv`: przebieg SA (`iteration;evaluations;best;current;temperature`), `evaluations` = zużyte oceny (FFE).
2. Wykresy i tabela:
   ```
   pip install -r scripts/requirements.txt
   python scripts/plot_generations.py   # -> results/plots/ea_*.png, sa_*.png, ea_vs_sa_*.png (oś x = FFE)
   python scripts/make_table.py         # -> results/tabela.md, results/tabela.csv
   ```

### Pojedynczy eksperyment i strojenie
Program uruchomiony z argumentami liczy jedną metodę na jednej instancji i **dopisuje** wynik do CSV w `results/`:
```
Travelling_Thief_Metaheuristics.exe --method ea --instance extra/kroA100_n495_uncorr-similar-weights_05.ttp --pm 0.5 --greedy-init 1 --runs 10 --out tuning/moje.csv
Travelling_Thief_Metaheuristics.exe --help
```
Seria eksperymentów (jeden parametr naraz, 10 uruchomień na wartość, każde na limicie 10 000 ocen, CSV + wykres w `results/tuning/`):
```
python scripts/run_experiments.py            # lista eksperymentów
python scripts/run_experiments.py ea_pm_swap # jeden
python scripts/run_experiments.py ea_tour --on easy1 medium1 hard1 extra   # na wybranych instancjach
python scripts/run_experiments_parallel.py --wszystko   # caly etap 1 rownolegle
python scripts/run_experiments_parallel.py ea_pop ea_pop_30k ea_pop_100k --on easy1 medium1 hard1 extra   # pop_size przy 10k, 30k i 100k FFE
```

## Założenia
- W mieście startowym złodziej nie zbiera przedmiotów (tylko z niego wyrusza).
- Budżet każdej metaheurystyki to limit ocen funkcji celu (`--max-evals`, domyślnie 10 000). EA sprawdza go przed każdą oceną, SA wlicza też oceny na automatyczne T0.
- `RENTING RATIO` jest wczytywany, ale pomijany w funkcji oceny (zgodnie z treścią).
- Plan przedmiotów dla trasy wyznacza heurystyka zachłanna: `zysk / (waga × droga_do_końca)`.

## Struktura
- include/ttp, src: kod C++
- data: instancje .ttp (easy/medium/hard/extra)
- configs: konfiguracje eksperymentów
- results: CSV z przebiegów
- scripts: analiza wyników w Pythonie
- tests: mała instancja do ręcznej weryfikacji funkcji oceny
