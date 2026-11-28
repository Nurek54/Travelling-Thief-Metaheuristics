#pragma once

#include <string>

enum class SelectionType {
    Tournament,
    Roulette
};

enum class CrossoverType {
    OX,
    PMX
};

enum class MutationType {
    Swap,
    Inversion
};

struct EAConfig {
    int popSize = 100;
    int generations = 0;          // 0 = bez limitu pokolen, konczy limit ocen
    double px = 0.7;
    double pm = 0.1;
    int tourSize = 5;
    int elitism = 1;
    int maxEvaluations = 10000;   // limit ocen funkcji celu (FFE), 0 = brak
    double greedyInit = 0.0;

    SelectionType selection = SelectionType::Tournament;
    CrossoverType crossover = CrossoverType::OX;
    MutationType mutation = MutationType::Inversion;
};

struct SAConfig {
    int iterations = 0;           // 0 = bez limitu iteracji, konczy limit ocen
    int maxEvaluations = 10000;   // limit ocen funkcji celu (FFE) razem z ocenami na auto T0
    double startTemperature = 0.0;
    double startAcceptance = 0.5;
    double coolingRate = 0.999;
    MutationType move = MutationType::Inversion;
    bool greedyStart = false;
    int logEvery = 100;
};

std::string describeConfig(const EAConfig& config);
std::string describeConfig(const SAConfig& config);
