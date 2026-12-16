# 🧭 Reading guide

[Home](../README.md) · [Datasets and code](../RESOURCES.md)

## Find a study from the survey

In the [paper explorer](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?), paste a Figure 4 label, an author and year such as *Wang et al. (2018b)*, or a DOI. A task code from Table 3 takes you to the corresponding research question, for example [P2 · Virtual metrology](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?task=P2). A four-digit year selects the publication year. The timeline dates the first public appearance of each contribution.

Some dataset names also identify a milestone. [WM-811K](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=WM-811K) opens the dataset paper. Choose [Dataset: WM-811K](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Dataset%3A%20WM-811K) for examples of studies using those wafer maps. The search suggestions include other benchmarks and simulation testbeds.

## A chip’s path through a factory

A wafer is a thin disc on which many chips are made together. It repeatedly visits tools that deposit, pattern, remove, or modify materials. Inspections and electrical tests reveal whether the resulting structures work. Wafers travel in lots, share machines, and may visit the same type of tool many times. The fab also needs stable supplies of power, cooling, air, and water.

AI can help at each of these scales. A defect detector interprets an image. A process model estimates a result before a slow measurement arrives. A scheduler chooses which lot a machine should process next. The information, actions, and evaluation measures differ across these tasks.

## Choose a reading path

| If you know… | Try… | Then follow the decision |
|---|---|---|
| Computer vision | [A1: wafer patterns](../papers/artifacts.md#a1) and [A2: local defects](../papers/artifacts.md#a2) | How does the result guide [inspection](../papers/artifacts.md#a6) or [yield diagnosis](../papers/artifacts.md#a5)? |
| Regression or time series | [P2: virtual metrology](../papers/processes.md#p2) and [E2: prognostics](../papers/equipment.md#e2) | Which measurement, correction, or maintenance action becomes possible? |
| Optimization or reinforcement learning | [P3: process development](../papers/processes.md#p3) and [R2: scheduling](../papers/production.md#r2) | How do actions affect quality, delivery, and later decisions? |
| Factory operations | [R4: bottlenecks](../papers/production.md#r4), [F1: utilities](../papers/fabs.md#f1), and [F2: capacity](../papers/fabs.md#f2) | Which shared resource limits the benefit of a local improvement? |

For wafer patterns, image anomalies, and lithography, start with MixedWM38, MIIC, and LithoBench. SECOM supplies tabular measurements for quality prediction and yield-loss diagnosis. The PHM 2016 CMP and PHM 2018 ion mill challenges cover virtual metrology and equipment prognosis. SMT2020 defines a factory scheduling testbed, and PySCFabSim provides a simulator. The [resource guide](../RESOURCES.md) links to the datasets, testbed paper, and implementations.

## From Perception to Autonomy

Five stages trace AI’s growing role in manufacturing:

| Stage | What it adds | Manufacturing example |
|---|---|---|
| Perception | Extract useful information from observations | Locate defects in an inspection image |
| Prediction | Estimate an unknown or future result | Estimate film thickness or a lot’s completion time |
| Reasoning | Compare explanations and choose evidence to distinguish them | Investigate which process or equipment condition caused a yield loss |
| Planning | Choose actions and their sequence | Select experiments, process settings, or dispatching actions |
| Autonomy | Execute decisions, observe their effects, and adjust using feedback | Coordinate actions and update decisions as manufacturing results arrive |

A workflow can span several stages or connect nonadjacent ones. For example, a virtual-metrology model predicts film thickness; a controller uses that prediction to adjust the next run. The practical question is how these stages work together to improve a manufacturing outcome.

## Terms you will meet

| Term | Plain meaning |
|---|---|
| Die | One chip region on a wafer |
| Wafer map | A spatial record of die locations and their test results |
| Yield | The fraction of products that meet the specified requirements |
| SEM | Scanning electron microscopy, used to image very small structures |
| Lithography | Transferring a pattern onto a wafer using exposure and resist processing |
| Mask | The pattern used to control where exposure occurs |
| OPC / ILT | Optical proximity correction / inverse lithography: methods for finding masks that print the intended pattern |
| Recipe | The settings used for a manufacturing operation |
| Metrology | Measuring properties such as thickness, dimensions, or material characteristics |
| Virtual metrology | Estimating such a measurement from other available data |
| Chamber | A processing space within a manufacturing tool |
| Qualification | Establishing that a tool or chamber can perform a specified operation acceptably |
| Lot | A group of wafers managed together in production |
| Dispatching | Selecting the next eligible job for a machine |
| Cycle time | The elapsed time a lot spends completing its manufacturing route |
| AMHS | Automated material handling system: equipment that moves material between locations |
| Run-to-run control | Adjusting settings for subsequent runs using feedback from earlier runs |

## Read a result in context

Each link below opens the studies behind one quantitative comparison. Follow **Paper** on a study card to read its experimental protocol.

| Comparison | What to look for |
| --- | --- |
| [Fig. 6 · Wafer patterns](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%206) | Compare recall by defect class on WM-811K. On MixedWM38, examine what changes when a pattern is added to a mixture. |
| [Fig. 8 · Defect inspection](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%208) | Read each pair on its own metric. The additional information can be a reference image, labels, or synthetic examples. |
| [Fig. 10 · Mask design](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%2010) | Compare nominal error with robustness and writing effort. Edge-placement error can be a violation count or a distance. |
| [Fig. 18 · Process control](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%2018) | A ratio below one means lower error against the named controller. Check the output, operating conditions, and preparation budget. |
| [Fig. 22 · Scheduling](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%2022) | A positive change means shorter cycle time. Check which products and priority groups benefit from the policy. |
| [Fig. 25 · Utilities](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=Fig.%2025) | Compare each strategy with its own baseline over the reported period. Distinguish plant measurements, physical trials, and simulations. |

The [stage guide](ai-stages.md) explains how studies were selected and how task assignments relate to the charts.
