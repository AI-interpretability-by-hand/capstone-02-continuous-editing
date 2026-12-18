# P2 · Reference report / 参考报告

[Brief · 任务](README.md) · [Saved measurements · 逐项结果](reference.json) · [Code · 代码](solution.py)

## Continuous interventions and reconstruction error

**Slope signs reversed in 22 of 24 published comparisons. In a separate constructed model the flipped slope moved from −0.886 to −0.811 when the residual was restored.**

| Arm | Slope | Mean absolute shift from raw |
|---|---:|---:|
| Raw | 0.7198 | 0 |
| PCA alone | 0.7874 | 0.1441 |
| Same | 0.8858 | 0.1441 |
| Flip | −0.8858 | 0.3842 |
| Same + residual | 0.8114 | 0.0650 |
| Flip + residual | −0.8114 | 0.3483 |

The probe target is attained to numerical precision after calibration. Adding the residual preserves that target but shifts the flipped slope by +0.0744. In the separate published table the two exceptions have seven DO primes at layers 30 and 35. This recount concerns point estimates alone.


### What could invalidate the interpretation?

In this design the third coordinate is discarded. If its downstream coefficient is zero, restored and projected edits should agree. A remaining difference would challenge the proposed explanation and call for checking the projection and row alignment.


### Transfer study

Use [the authors’ implementation](https://github.com/herbert-zhou/contVar_intervention_ICL/blob/d0d0dbc8091aaf351eccb1e229a7ed0e4e58e904/src/contvar_intervention/intervention.py#L916-L977) on licensed activations, freeze train-only transforms, hold out entire verbs, and evaluate matched target pairs. Preserve original and reconstructed baselines. Report uncertainty over verbs.


## 连续变量干预与重建误差

**论文表 2 的 24 组中有 22 组斜率变号。在单独构造的模型上，补回残差使翻转后的斜率从 −0.886 变为 −0.811。**

六行斜率依次为 0.7198、0.7874、0.8858、−0.8858、0.8114、−0.8114。四组编辑都在数值精度内命中探针目标，补回残差却使翻转斜率上升约 0.0744。原表中两项不变号的例外都在七个双宾语例句后，分别是第 30 和 35 层。计数只针对点估计。

### 什么会推翻解释？

本设计丢弃第三维。若其下游权重为零，补残差和不补残差应当一致。若差异仍在，需重新审查投影和行对应关系。

### 迁移研究设计

用[作者实现](https://github.com/herbert-zhou/contVar_intervention_ICL/blob/d0d0dbc8091aaf351eccb1e229a7ed0e4e58e904/src/contvar_intervention/intervention.py#L916-L977)处理获准使用的激活。按动词整体留出，冻结训练集拟合的变换，同一目标句对上比较，保留原始与重建基线。按动词估计不确定性。

The measurements above come from the packaged calculation. The transfer study is a proposed experiment. 上述测量取自本目录的实际计算。迁移研究为待执行的实验设计。
