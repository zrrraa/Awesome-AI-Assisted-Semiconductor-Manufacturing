# AI stages in semiconductor manufacturing

A study can address several AI stages. The labels describe what its methods do and what the authors evaluate.

| Stage | Manufacturing role |
| --- | --- |
| L1 · Perception | Recognize patterns, defects, or operating states in observations. |
| L2 · Prediction | Estimate an unmeasured property or future outcome, such as the contour a mask will print. |
| L3 · Reasoning | Compare explanations for an observation and identify evidence that can distinguish them. |
| L4 · Planning | Choose a manufacturing action, such as a recipe, measurement site, or lot assignment. |
| L5 · Autonomy | Execute an action, observe its effects, and use that feedback to choose the next action in a simulated or operating environment. |

## Manufacturing scope and task

The task identifies the manufacturing objective. The scope identifies the part of the factory where the study evaluates the outcome. For example, [Geurtsen et al.](../papers/equipment.md#geurtsen2022maintenance) schedule maintenance, an equipment task, and evaluate its effect on production throughput.

## Reading the charts

In Figure 3, each cell shows the percentage of studies in one scope that address a particular stage. A study can contribute to several cells in its row. Two studies are counted under the scope of their evaluated outcome. Geurtsen et al. evaluate the production effects of maintenance scheduling, and Hong et al. evaluate facility capacity. Three production studies provide simulation testbeds and contribute to the scope total alone. The [study assignments](assets/reviewed-studies.csv) list the task, scope, and stages for each study.

The annual chart groups studies by publication year. Choose **Studies** for the total, **M1–M5** for manufacturing scopes, or **L1–L5** for stage assignments. Figure 4 in the survey dates each advance by its first public appearance. The [timeline index](../data/figure4-index.csv) identifies the publication behind each label.
