# P2 · Continuous interventions and reconstruction error

**The probe has the same flipped target. Does restoring the discarded residual change the downstream response?**

[中文任务](#zh) · [Worked tutorial](WALKTHROUGH.md) · [Reference report](REPORT.md)

## Set up

Use Python 3.10–3.13 with NumPy. The included files run on a CPU, without API keys, model downloads or external data. Run commands in this folder. On Windows, use `py` in place of `python` if needed.

```sh
python -m pip install -r requirements.txt
python test_student.py
```

The first run should fail at each unfinished task. Edit the three marked blocks in [starter.py](starter.py). Preserve the function signatures. Rerun the tests after each block. Record your prediction before looking at [solution.py](solution.py).

### Optional PyTorch run

With a matching [PyTorch installation](https://pytorch.org/get-started/locally/), run `python gpu.py --device auto --check` for the companion implementation and the NumPy comparison. Use `--device cuda` to require CUDA, or `--device cpu` to run PyTorch on the CPU. Record the actual device when reporting timings. The core starter and tests need only NumPy.

## Data and measurement

The constructed CSV has 15 groups with four states per group. Hold out groups with index congruent to 1 modulo 3. The separate [table2.csv](table2.csv) is a transcription of the two slope columns for Original and Flip from [Zhou et al., EMNLP 2026, Table 2](https://aclanthology.org/2026.emnlp-main.989.pdf#page=15). No language model weights are consumed. Here the synthetic probe uses ordinary least squares on logits. The paper uses beta regression for verb bias.


On two standardized PCA coordinates z, fit the affine score βᵀz + c. For target t, add β times the score error divided by βᵀβ. The error is logit(t) − βᵀz − c. A displacement orthogonal to β preserves the score and increases the length of the minimal step. Save the raw vector minus its unedited PCA reconstruction.


## Assignment

1. Fit the basis, scales and probe exclusively on training groups.
2. Derive the shortest step and check its target, length and singular case.
3. Use identical held-out rows for raw, reconstructed, calibrated, flipped and both residual-restored edits. Compare target error, mean absolute behavioral change and regression slope. Verify the 24 paper signs separately.


**Independent study.** Replace the coefficient of h₂ in the downstream function with 0, 1, 2, 4 and 8, holding the fitted probe fixed. For each row take Flip minus Same with and without residuals. Plot both the mean and the mean absolute value of the paired difference.


Recount signs in the paper, then report six constructed controls and one held-out-group evaluation. Include your completed code, hypotheses, row counts, a labeled figure, and a one-page report. Explain one result that would make you revise your interpretation.

## Check your work

```sh
python test_student.py
python starter.py
python -m unittest -v
python solution.py
```

The first two commands run your code. The last two run the reference tests and solution. The [saved run](reference.json) is an audit trail. Compare the scientific quantities with tolerances. Minor numerical differences are possible across platforms. The checks include independent inputs and invariants. Passing them covers implementation only.

## Rubric · 100 points

| Points | Evidence |
|---:|---|
| 10 | A prediction with the expected sign or failure case, recorded before the run |
| 30 | Ten points per tested function, `fit`, `move`, `arms` |
| 15 | Exact data split or pairing, input provenance, recorded environment and repeatable command |
| 15 | Complete result table, annotated visual and a calculation checked by hand |
| 20 | Independent study with a controlled change, predicted outcome and executed check |
| 10 | A defensible limit on the claim and a concrete disconfirming observation |

<a id="zh"></a>

## 连续变量干预与重建误差

**给探针设定相同的翻转目标，把降维时丢掉的分量加回来，模型反应还一样吗？**

在本目录运行页首命令。使用 Python 3.10 至 3.13 和 NumPy，普通 CPU 即可，无需额外权重和数据。Windows 如需使用 Python 启动器，可将命令里的 `python` 换成 `py`。第一次运行 `python test_student.py`，未完成的任务会报错。在 [starter.py](starter.py) 中按标记完成三处函数，保留函数签名。先写下预测，逐步运行测试，最后再对照参考实现。

### 可选的 PyTorch 对照

安装与平台匹配的 [PyTorch](https://pytorch.org/get-started/locally/) 后，运行 `python gpu.py --device auto --check`，并对照 NumPy 结果。指定 `--device cuda` 强制使用 CUDA，或 `--device cpu` 在 CPU 上运行。记录耗时时注明实际设备。核心练习和测试只需要 NumPy。

### 数据与测量

构造表含 15 组，每组 4 个状态。编号除以三余一的组全部留出。另一个 [table2.csv](table2.csv) 来自 [Zhou 等，EMNLP 2026，表二](https://aclanthology.org/2026.emnlp-main.989.pdf#page=15) 的原偏好与翻转两列斜率。程序不加载语言模型权重。教学探针对对数胜算做最小二乘，原论文对动词偏好使用贝塔回归。

在两个标准化主成分坐标 z 上拟合仿射分数 βᵀz + c。设目标为 t，用 β 乘分差 logit(t) − βᵀz − c 再除以 βᵀβ 得到位移。垂直于 β 的额外位移不变分数，只增加长度。保留原始向量与未编辑重建之间的差。

### 实验任务

1. 基、尺度和读出只用训练组拟合。
2. 推导最短位移，检查目标、长度与退化情形。
3. 同一组留出行分别做原样、重建、校准、翻转、校准补残差和翻转补残差。比较目标误差、平均绝对行为变化和斜率。单独核验论文的 24 对符号。

**独立研究。** 固定探针，把下游函数 h₂ 的系数依次设为 0、1、2、4、8。逐行计算保留和丢弃残差时的翻转减校准。对两个结果之差绘制均值和平均绝对值。

复算原表的斜率符号，另交六组构造对照和一次留组验证。附上完整代码、预先写下的假说、数据行数、带标注的图和一页报告。说明什么结果会让你改变解释。

运行上方核对区的四条命令。前两条检查并运行你的代码，后两条检查并运行参考实现。与 [参考输出](reference.json) 比较时允许浮点误差。测试通过只占实现部分的分数。[逐步讲解](WALKTHROUGH.md) 按视频顺序定位到文件与代码行。[参考报告](REPORT.md) 给出基线结果和进一步检验。

### 评分标准 · 100 分

| 分数 | 依据 |
|---:|---|
| 10 | 运行前写明预期方向或失败情形 |
| 30 | 三个函数各 10 分，要求实现正确并通过测试 |
| 15 | 划分或配对正确，注明数据来源、运行环境和复现命令 |
| 15 | 完整表格、有标注的图、至少一项手算核对 |
| 20 | 独立研究包含受控改变、可检验预测和实测结果 |
| 10 | 说明结论适用范围，并给出具体的反驳条件 |

## Reproduction record · 复现记录

[Background paper · 对读文献](https://aclanthology.org/2026.emnlp-main.989/) · Zhou, McCoy & Frank · Causal Interventions on Continuous Variables

[Related chapters · 对读章节](https://ai-interpretability-by-hand.chris02.chatgpt.site/#05) · 05 · 07 · 08 · T1

The original teaching dataset in [data.csv](data.csv) comes from `generate()` in this folder. The first test regenerates it in memory and compares every row. Run used Python 3.12 and NumPy 2.3.5. 教学数据由本目录的 `generate()` 产生。第一项测试会在内存中重新生成并逐行核对。参考运行使用 Python 3.12 和 NumPy 2.3.5。

SHA-256 · `e684a06f5041cacbda1161e672c698b921d626433556e1159f15c999bd692ae1`
