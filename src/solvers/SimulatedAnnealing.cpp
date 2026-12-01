#include "ttp/solvers/SimulatedAnnealing.h"

#include <cmath>
#include <stdexcept>

#include "ttp/operators/Mutation.h"
#include "ttp/solvers/Greedy.h"

static void makeNeighbour(Individual& individual, MutationType move, Rng& rng) {
    int n = static_cast<int>(individual.route.size());
    int i = rng.uniformInt(0, n - 1);
    int j = rng.uniformInt(0, n - 1);

    if (move == MutationType::Swap) {
        swapCities(individual.route, i, j);
    } else {
        if (i > j) {
            int temp = i;
            i = j;
            j = temp;
        }
        reverseSegment(individual.route, i, j);
    }

    individual.evaluated = false;
}

// auto T0 ze sredniego pogorszenia po 100 losowych ruchach
// T = pogorszenie / -ln(acceptance)
static double estimateStartTemperature(const Individual& start, Evaluator& evaluator, MutationType move,
                                       double acceptance, Rng& rng) {
    double sumWorse = 0.0;
    int countWorse = 0;
    for (int k = 0; k < 100; k++) {
        Individual neighbour = start;
        makeNeighbour(neighbour, move, rng);
        evaluator.evaluate(neighbour);

        double delta = neighbour.fitness - start.fitness;
        if (delta < 0) {
            sumWorse += -delta;
            countWorse++;
        }
    }

    if (countWorse == 0) {
        return 1.0;
    }
    double averageWorse = sumWorse / countWorse;
    return averageWorse / -std::log(acceptance);
}

SAResult runSimulatedAnnealing(const Problem& problem, const Distance& distance, Evaluator& evaluator,
                               const SAConfig& config, Rng& rng) {
    SAResult result;
    long long evaluationsAtStart = evaluator.getCount();

    if (config.iterations <= 0 && config.maxEvaluations <= 0) {
        throw std::runtime_error("SA: podaj limit iteracji albo limit ocen");
    }

    // start losowy albo zachlanny
    Individual current;
    if (config.greedyStart) {
        int startCity = rng.uniformInt(0, problem.numCities - 1);
        current = makeNearestNeighbourIndividual(problem, distance, startCity);
    } else {
        current = makeRandomIndividual(problem, rng);
    }
    evaluator.evaluate(current);

    // T0 podane albo auto
    double temperature = config.startTemperature;
    if (temperature <= 0.0) {
        temperature = estimateStartTemperature(current, evaluator, config.move, config.startAcceptance, rng);
    }
    result.startTemperature = temperature;
    result.best = current;
    result.history.push_back({0, evaluator.getCount() - evaluationsAtStart, result.best.fitness, current.fitness,
                              temperature});

    for (int iteration = 1; config.iterations <= 0 || iteration <= config.iterations; iteration++) {
        if (config.maxEvaluations > 0 && evaluator.getCount() - evaluationsAtStart >= config.maxEvaluations) {
            break;
        }

        // sasiad = kopia + jeden ruch
        Individual neighbour = current;
        makeNeighbour(neighbour, config.move, rng);
        evaluator.evaluate(neighbour);

        double delta = neighbour.fitness - current.fitness;
        if (delta >= 0) {
            current = neighbour;
        } else {
            // gorszy bierzemy z prawd exp(delta/T)
            double acceptProbability = std::exp(delta / temperature);
            if (rng.uniformReal() < acceptProbability) {
                current = neighbour;
            }
        }

        if (current.fitness > result.best.fitness) {
            result.best = current;
        }

        // chlodzenie
        temperature = temperature * config.coolingRate;

        if (iteration % config.logEvery == 0) {
            result.history.push_back({iteration, evaluator.getCount() - evaluationsAtStart, result.best.fitness,
                                      current.fitness, temperature});
        }
    }

    return result;
}
