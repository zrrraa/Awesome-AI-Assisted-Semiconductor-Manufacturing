# 🧰 Datasets & code

[← Home](README.md) · [Paper collection](README.md#browse-by-manufacturing-task) · [Reading guide](docs/getting-started.md)

Public datasets, benchmarks, and implementations for hands-on work. Each entry links to its project or dataset paper.

[Wafer patterns](#wafer-patterns) &nbsp; / &nbsp; [Image defects](#image-defects) &nbsp; / &nbsp; [Lithography](#lithography) &nbsp; / &nbsp; [Quality prediction and diagnosis](#quality-prediction-and-diagnosis) &nbsp; / &nbsp; [Process metrology and equipment health](#process-metrology-and-equipment-health) &nbsp; / &nbsp; [Scheduling](#scheduling)

## Wafer patterns

<a id="wm811k"></a>

### [WM-811K (dataset paper)](https://doi.org/10.1109/TSM.2014.2364237)

Production wafer maps with die-level test results and labels for spatial failure patterns.

[A1 · Wafer spatial-pattern analysis](papers/artifacts.md#a1)

<a id="mixedwm38"></a>

### [MixedWM38](https://github.com/Junliangwangdhu/WaferMap)

Wafer maps with single and mixed defect patterns, download links, and baseline code. The release includes generated maps used to balance patterns.

[A1 · Wafer spatial-pattern analysis](papers/artifacts.md#a1)

## Image defects

<a id="miic"></a>

### [MIIC](https://github.com/wenbihan/MIIC-IAD)

SEM images of integrated circuits for anomaly detection and localization, with bounding boxes and pixel masks. The project specifies non-commercial research use.

[A2 · Local defect detection and localization](papers/artifacts.md#a2)

## Lithography

<a id="lithobench"></a>

### [LithoBench](https://github.com/shelljane/lithobench)

Circuit-layout datasets and a learning framework for lithography simulation and mask optimization, with baseline models.

[A3 · Computational lithography](papers/artifacts.md#a3)

<a id="openilt"></a>

### [OpenILT](https://github.com/OpenOPC/OpenILT)

An implementation platform for inverse lithography, including lithography models, mask optimizers, and benchmark examples.

[A3 · Computational lithography](papers/artifacts.md#a3)

## Quality prediction and diagnosis

<a id="secom"></a>

### [SECOM](https://archive.ics.uci.edu/dataset/179/secom)

Process measurements and pass/fail outcomes for feature selection and quality classification: 1,567 examples, 591 features, and missing values.

[Lee et al. compared variable-selection methods on SECOM for yield-loss diagnosis](papers/artifacts.md#lee2022a06d0).

## Process metrology and equipment health

<a id="phm2016-cmp"></a>

### [PHM 2016 CMP challenge](https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf)

Estimate wafer material removal rate from polishing-tool signals. The virtual metrology studies use this task to assess predictions before physical measurements return.

[P2 · Virtual metrology](papers/processes.md#p2)

<a id="phm2018-ion-mill"></a>

### [PHM 2018 ion mill challenge](https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-phm-society-2018-b/phm-data-challenge-6/)

Predict the time remaining to three cooling-system faults from ion mill sensor histories. Distinct failure modes support separate evaluations.

[E2 · Prognostics and maintenance](papers/equipment.md#e2)

## Scheduling

<a id="smt2020"></a>

### [SMT2020](https://doi.org/10.1109/TSM.2020.3001933)

A semiconductor manufacturing testbed for comparing dispatch decisions under specified product mixes, routes, and equipment constraints.

[R2 · Scheduling and dispatching](papers/production.md#r2)

<a id="pyscfabsim"></a>

### [PySCFabSim](https://github.com/prosysscience/PySCFabSim-release)

A semiconductor fab simulator with dispatching experiments and reinforcement-learning interfaces. Its documentation links to the SMT2020 testbed.

[R2 · Scheduling and dispatching](papers/production.md#r2)


## Choosing an evaluation

Match the evaluation to the decision you want to support. For wafer maps, record which patterns and label definitions are used. For lithography, report the layout set, lithography model, and optimization objective. For scheduling, specify the factory configuration, product mix, and dispatching rules. These choices determine what a result means.

[Suggest a resource or report a broken link.](https://github.com/zrrraa/Awesome-AI-Assisted-Semiconductor-Manufacturing/issues/new/choose)
