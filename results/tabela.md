# Porównanie metod

## Losowy [10k]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 36538.03 | -915.81 | 20308.58 | 5329.70 | 10000 | 75.1 |
| berlin52_n255_bounded-strongly-corr_05 | 105229.32 | 56998.19 | 88200.96 | 6418.18 | 10000 | 71.3 |
| kroA150_n745_uncorr-similar-weights_05 | -164565.31 | -362260.13 | -254841.54 | 27408.73 | 10000 | 252.0 |
| kroA150_n745_bounded-strongly-corr_05 | 43561.86 | -169545.15 | -44595.09 | 27562.46 | 10000 | 246.2 |
| a280_n1395_uncorr-similar-weights_05 | 373223.30 | 342050.80 | 358565.70 | 4162.70 | 10000 | 507.0 |
| a280_n1395_bounded-strongly-corr_05 | 696952.81 | 672388.12 | 685325.80 | 3038.55 | 10000 | 491.3 |
| kroA100_n495_uncorr-similar-weights_05 | -92772.64 | -278177.34 | -172055.93 | 22635.12 | 10000 | 157.1 |

## Zachłanny [n]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 58571.98 | 46763.61 | 54141.28 | 2827.05 | 52 | 0.6 |
| berlin52_n255_bounded-strongly-corr_05 | 122451.86 | 109463.54 | 116946.60 | 3542.30 | 52 | 0.7 |
| kroA150_n745_uncorr-similar-weights_05 | 167631.27 | 134871.09 | 152533.83 | 7896.34 | 150 | 8.7 |
| kroA150_n745_bounded-strongly-corr_05 | 350338.26 | 302200.79 | 326767.71 | 12109.13 | 150 | 8.7 |
| a280_n1395_uncorr-similar-weights_05 | 446832.29 | 421692.73 | 437465.46 | 4606.59 | 280 | 37.7 |
| a280_n1395_bounded-strongly-corr_05 | 745530.02 | 729636.63 | 739152.18 | 3552.81 | 280 | 32.3 |
| kroA100_n495_uncorr-similar-weights_05 | 99740.57 | 61744.91 | 82681.11 | 9039.46 | 100 | 3.2 |

## EA start [10x]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 62432.66 | 58031.20 | 60457.60 | 1230.80 | 10000 | 39.8 |
| berlin52_n255_bounded-strongly-corr_05 | 129580.09 | 124795.51 | 127863.62 | 1356.59 | 10000 | 37.9 |
| kroA150_n745_uncorr-similar-weights_05 | 49927.85 | 36985.13 | 44082.49 | 4095.85 | 10000 | 181.9 |
| kroA150_n745_bounded-strongly-corr_05 | 262642.17 | 222266.84 | 239584.31 | 11025.25 | 10000 | 173.5 |
| a280_n1395_uncorr-similar-weights_05 | 409265.71 | 400852.05 | 404446.38 | 2939.28 | 10000 | 323.6 |
| a280_n1395_bounded-strongly-corr_05 | 722538.76 | 714249.53 | 718283.82 | 2063.21 | 10000 | 326.1 |
| kroA100_n495_uncorr-similar-weights_05 | 55452.80 | 35563.75 | 45947.63 | 6250.26 | 10000 | 100.1 |

## SA start [10x]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 67206.08 | 63138.78 | 65192.26 | 1256.27 | 10000 | 64.9 |
| berlin52_n255_bounded-strongly-corr_05 | 131557.81 | 129637.39 | 130451.37 | 654.71 | 10000 | 60.7 |
| kroA150_n745_uncorr-similar-weights_05 | 133731.26 | 123072.21 | 127350.36 | 3377.53 | 10000 | 232.1 |
| kroA150_n745_bounded-strongly-corr_05 | 324881.64 | 303278.50 | 311165.49 | 5941.01 | 10000 | 225.0 |
| a280_n1395_uncorr-similar-weights_05 | 421399.49 | 415128.10 | 418091.69 | 1827.23 | 10000 | 483.6 |
| a280_n1395_bounded-strongly-corr_05 | 736446.92 | 725949.77 | 728992.89 | 3001.38 | 10000 | 465.3 |
| kroA100_n495_uncorr-similar-weights_05 | 93868.70 | 83267.39 | 89461.48 | 3736.74 | 10000 | 140.2 |

## EA dostrojony [10x]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 67514.31 | 63453.73 | 65740.16 | 1180.77 | 10000 | 57.8 |
| berlin52_n255_bounded-strongly-corr_05 | 133165.12 | 131055.00 | 132004.03 | 577.83 | 10000 | 52.5 |
| kroA150_n745_uncorr-similar-weights_05 | 173714.80 | 169865.49 | 172287.61 | 1239.18 | 10000 | 190.2 |
| kroA150_n745_bounded-strongly-corr_05 | 359233.80 | 353388.62 | 355518.48 | 1999.83 | 10000 | 180.8 |
| a280_n1395_uncorr-similar-weights_05 | 458608.60 | 455958.03 | 457116.54 | 940.08 | 10000 | 419.6 |
| a280_n1395_bounded-strongly-corr_05 | 754064.73 | 752496.80 | 753350.16 | 459.16 | 10000 | 357.7 |
| kroA100_n495_uncorr-similar-weights_05 | 109689.51 | 105172.52 | 107100.62 | 1541.34 | 10000 | 115.6 |

## SA dostrojony [10x]

| instancja | best | worst | avg | std | ocen | czas [ms] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 66894.15 | 62639.61 | 64841.61 | 1060.67 | 10000 | 65.4 |
| berlin52_n255_bounded-strongly-corr_05 | 132883.15 | 129498.70 | 131229.73 | 1154.67 | 10000 | 59.8 |
| kroA150_n745_uncorr-similar-weights_05 | 175423.72 | 163851.55 | 168603.41 | 2890.86 | 10000 | 235.2 |
| kroA150_n745_bounded-strongly-corr_05 | 357190.67 | 348485.54 | 352119.01 | 2319.15 | 10000 | 225.0 |
| a280_n1395_uncorr-similar-weights_05 | 456401.27 | 451369.50 | 454437.04 | 1447.42 | 10000 | 479.6 |
| a280_n1395_bounded-strongly-corr_05 | 752379.04 | 747944.60 | 750761.79 | 1496.56 | 10000 | 411.6 |
| kroA100_n495_uncorr-similar-weights_05 | 108121.13 | 100830.29 | 104718.55 | 2290.95 | 10000 | 145.9 |

## Średnie wyniki (avg)

| instancja | Losowy [10k] | Zachłanny [n] | EA start [10x] | SA start [10x] | EA dostrojony [10x] | SA dostrojony [10x] |
|---|---:|---:|---:|---:|---:|---:|
| berlin52_n255_uncorr-similar-weights_05 | 20308.58 | 54141.28 | 60457.60 | 65192.26 | 65740.16 | 64841.61 |
| berlin52_n255_bounded-strongly-corr_05 | 88200.96 | 116946.60 | 127863.62 | 130451.37 | 132004.03 | 131229.73 |
| kroA150_n745_uncorr-similar-weights_05 | -254841.54 | 152533.83 | 44082.49 | 127350.36 | 172287.61 | 168603.41 |
| kroA150_n745_bounded-strongly-corr_05 | -44595.09 | 326767.71 | 239584.31 | 311165.49 | 355518.48 | 352119.01 |
| a280_n1395_uncorr-similar-weights_05 | 358565.70 | 437465.46 | 404446.38 | 418091.69 | 457116.54 | 454437.04 |
| a280_n1395_bounded-strongly-corr_05 | 685325.80 | 739152.18 | 718283.82 | 728992.89 | 753350.16 | 750761.79 |
| kroA100_n495_uncorr-similar-weights_05 | -172055.93 | 82681.11 | 45947.63 | 89461.48 | 107100.62 | 104718.55 |
