# AI stages in semiconductor manufacturing

A study can address several AI stages. The labels describe what its methods do and what the authors evaluate.

| Stage | Manufacturing role |
| --- | --- |
| L1 · Perception | Recognize patterns, defects, or operating states in observations. |
| L2 · Prediction | Estimate an unmeasured property or future outcome, such as the contour a mask will print. |
| L3 · Reasoning | Compare explanations for an observation and identify evidence that can distinguish them. |
| L4 · Planning | Choose a manufacturing action, such as a recipe, measurement site, or lot assignment. |
| L5 · Autonomy | Execute an action, observe its effects, and use that feedback to choose the next action in a simulated or operating environment. |

## How we selected studies

We searched IEEE Xplore, the ACM Digital Library, ScienceDirect, conference proceedings, institutional repositories, and arXiv through 11 October 2026 and followed references back to earlier studies. Queries paired manufacturing terms such as *semiconductor*, *wafer*, and *fab* with method terms such as *machine learning*, *deep learning*, *reinforcement learning*, and *Bayesian optimization*. Task terms included wafer maps, defect detection, computational lithography, and yield prediction for artifacts, virtual metrology and recipe optimization for processes, fault diagnosis for equipment, scheduling and material handling for production, and energy optimization and capacity planning for fabs.

Studies needed experimental or analytical evidence for a semiconductor manufacturing task. We considered the manufacturing contribution, benchmark or industrial evidence, publication status, and OpenAlex citations in light of publication age. For studies using the same benchmark, we favored work that exposed a new operating condition or failure mode. The [six quantitative comparisons](getting-started.md#read-a-result-in-context) retain the original metrics, splits, baselines, and operating conditions.

## Manufacturing scope and task

Table 3 lists the stages evaluated by at least one study in each task. The task identifies the manufacturing objective. The scope identifies the part of the factory where the study evaluates the outcome. For example, [Geurtsen et al.](../papers/equipment.md#geurtsen2022maintenance) schedule maintenance, an equipment task, and evaluate its effect on production throughput.

## Reasoning and feedback

A controller can bring a process back to target while the cause of drift remains uncertain. If a recipe change and chamber service are both plausible remedies, deciding between them requires evidence about the source of the drift.

Of the 26 studies tagged for [reasoning](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=L3), 11 concern yield-loss diagnosis and six concern equipment faults. One study also evaluates [closed-loop decisions](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=L3%20L5). [Immordino et al.](../papers/production.md#immordino2026c973d) varied features of lots in simulated queues to see when a trained dispatcher would change its choice. Here the explanation concerns a scheduling decision. Diagnosing a physical fault involves a different question.

Try combining stage and task codes in the search box. [P4 L5](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=P4%20L5) selects closed-loop process control, and [R2 L5](https://zrrraa.github.io/Awesome-AI-Assisted-Semiconductor-Manufacturing/explore.html?q=R2%20L5) selects closed-loop scheduling. Each study must match every code. The [study assignments](assets/reviewed-studies.csv) record the roles evaluated in each paper.

## Where feedback was tested

Of the 35 studies at L5, 11 address run-to-run and feedback control (P4) and 13 address scheduling and dispatching (R2). In both tasks the outcome of one action informs the next. A wafer measurement guides the next recipe adjustment, and a tool assignment changes the queues facing the dispatcher.

The [evaluation settings for all 35 studies](assets/closed-loop-studies.csv) distinguish the environment in which a policy acts from the source of its data. For example, a simulator can use factory records to test a new schedule. Three R2 studies also report trials or deployment in operating fabs at [Seagate](../papers/production.md#konstantelos20222142f), [Renesas](../papers/production.md#adamson20232c945), and [Micron](../papers/production.md#sood2024212cc). Page numbers count from the first page of each source PDF.

## Reading the charts

In Figure 3, each cell shows the percentage of studies in one scope that address a particular stage. A study can contribute to several cells in its row. Two studies are counted under the scope of their evaluated outcome. Geurtsen et al. evaluate the production effects of maintenance scheduling, and Hong et al. evaluate facility capacity. Three production studies provide simulation testbeds and contribute to the scope total alone. The [study assignments](assets/reviewed-studies.csv) list the task, scope, and stages for each study.

The annual chart groups studies by publication year. Choose **Studies** for the total, **M1–M5** for manufacturing scopes, or **L1–L5** for stage assignments. Figure 4 in the survey dates each advance by its first public appearance. The [timeline index](../data/figure4-index.csv) identifies the publication behind each label.
