# P2 · Continuous interventions and reconstruction error / 连续变量干预与重建误差

[Project brief · 项目说明](README.md)

## 1. Separate two predictions · 让两个输出分开

[starter.py · 30](starter.py#L30)

Start with a target of three quarters. Suppose the fitted probe reaches exactly that number after editing a vector. Will a downstream model choose the corresponding sentence three quarters of the time? Save a prediction and a reason. In this project we can hold the probe output fixed while changing an internal coordinate the probe cannot see.

把目标设为四分之三。编辑后探针精确到达目标，下游模型就会以四分之三的概率选择相应句子吗？先记下预测和理由。本项目固定探针输出，同时改变它看不到的一个内部坐标。

## 2. Locate the published evidence · 原表给了什么

[solution.py · 68](solution.py#L68)

Begin at the paper check. Open the small table beside it. Each row contains a context length, a prime construction, a layer, and two slopes. These entries come from Table Two of the study by Zhou, McCoy and Frank. They let us audit the sign pattern without loading the original language model or estimating a new slope.

先看论文核对函数和配套小表。每行是上下文长度、启动句式、层号和两条斜率。数据来自 Zhou、McCoy 和 Frank 论文表二。无需加载原模型或重新拟合，就能核对符号模式。

## 3. Find the exceptions · 找出例外

[solution.py · 73](solution.py#L73)

Multiply each original slope by the corresponding flipped slope. A negative product indicates opposite signs. Filter the other rows into a separate list. You should find two cases, both with seven double object primes, at layers thirty and thirty five. The remaining twenty two rows reverse sign. A count of signs alone gives no paired significance test.

把原始和翻转斜率相乘，负积表示异号。筛出其他行，得到七个双宾语例句的第三十层和第三十五层。剩余二十二组变号。符号计数本身不能替代配对显著性检验。

## 4. Construct a second system · 另建可检查模型

[solution.py · 11](solution.py#L11)

Now switch to the generator. This is a separate teaching model with a known downstream function. Fifteen groups stand in for verbs. Give each group a raw log odds value between negative two and positive two. Transform that value to a probability with the logistic function. Each of four states in the group shares this label.

现在看另一个构造模型，下游函数已知。十五个组代表动词，初始对数胜算从负二到正二，用逻辑函数转成概率。每组四个状态共用这一标签。

## 5. Make four states · 构造四个状态

[solution.py · 16](solution.py#L16)

Write the two auxiliary signs in a small four row table. The first state coordinate carries the group value plus a perturbation. The next carries the product of the signs at a larger scale. The last carries a smaller signal. Because every combination appears, you can verify by summation that the third coordinate is uncorrelated with the first two.

用四行表列出两个辅助符号。第一维是组值加扰动，第二维是放大的符号乘积，末维是较小的信号。四种组合齐全，逐行求和可验证末维与前两维都不相关。

## 6. Hold out whole groups · 让整个组留出

[solution.py · 79](solution.py#L79)

Read the split as a condition on the group index. Every third group, starting with index one, is reserved. Forty states remain for fitting and twenty for measurement. Print the unique identifiers on both sides and compare them. If a test label also appeared through another row of its own group, we would be evaluating an easier question.

从编号一开始每三组留一组。四十个状态用于训练，二十个用于测量。打印两边唯一组号并核对。若测试标签已通过同组另一行进入训练，问题便简单了。

## 7. Work on the log odds scale · 转到对数胜算

[solution.py · 23](solution.py#L23)

The target probability must lie strictly between zero and one before taking log odds. Clip to a small open interval, then take the logarithm of the odds. Check one half and three quarters by hand. One half becomes zero. Three quarters becomes the natural logarithm of three. That difference is the adjustment our linear score must supply.

取对数胜算前要把概率限制在零和一之间。裁到靠近两端的有限区间，再取胜算对数。二分之一变成零，四分之三变成三的自然对数。两者之差就是线性分数所需的改变量。

## 8. Fit the coordinate system · 训练集里拟合坐标

[starter.py · 30](starter.py#L30)

For task one, compute the training mean and subtract it from every training state. Take the compact singular value decomposition and select the first two right singular vectors. Store them as columns. Our inputs have three coordinates. Your projection matrix of basis vectors should have three rows and two columns. Check this before fitting the regression.

第一题用训练均值中心化训练状态，做紧致奇异值分解，前两个右奇异向量按列保存。输入三维，基矩阵应有三行两列，回归前先查形状。

## 9. Freeze the scales · 固定尺度

[solution.py · 34](solution.py#L34)

Project the centered states onto those two axes and compute a standard deviation for each column. Divide by those deviations and save them. Reuse both scales at test time. This operation also defines our measure of distance. A step of one standardized unit along either axis costs the same here, even if their original lengths differ.

把中心化状态投到两轴，逐列求标准差并除以标准差。测试时复用训练尺度。这也规定了距离的含义，两轴上同样一个标准差的步长代价相同，原空间的长度却可能不同。

## 10. Choose a transparent probe · 选择教学读出

[solution.py · 37](solution.py#L37)

Append a column of ones for the intercept. Solve a least squares problem against the log odds of each group label. The last coefficient is the intercept and the others form the direction. Our small model uses this explicit regression so every step can be checked. The published work uses beta regression for its bounded preference measure.

补一列一作为截距，对组标签的对数胜算做最小二乘。最后一项是截距，其他系数组成方向。教学模型用这种透明的回归方便核对。原论文用贝塔回归处理有界偏好。

## 11. Find the shortest step · 寻找最短位移

[starter.py · 36](starter.py#L36)

At task two, let the fitted coefficient vector be one, two. Suppose the linear score is currently zero and the desired probability is three quarters. Many displacements have dot product log three with that vector. Which displacement has the smallest Euclidean norm in the standardized coordinates? Draw the line of valid endpoints and drop a perpendicular.

第二题把系数设成一、二，当前线性分数为零，目标概率四分之三。许多位移与系数的内积都等于三的对数。哪一个在标准化坐标里最短？画出可行终点的直线并作垂线。

## 12. Divide by squared length · 除以长度平方

[solution.py · 44](solution.py#L44)

The shortest displacement is parallel to the coefficients. Multiply the coefficients by the required score change and divide by their squared length. With one and two, that denominator is five. Check your result by taking the dot product again. A denominator of zero means the chosen coordinates cannot change the score. Make this failure explicit in code.

最短位移平行于系数。用所需分差乘系数，再除以系数的长度平方。一和二的分母是五。用内积回代核对。分母为零表示所选坐标无法改变分数，代码要明确报错。

## 13. Test minimality · 验证最短性

[test_project.py · 19](test_project.py#L19)

Reaching a target alone cannot certify a minimum. Add a vector pointing two units right and one unit down. Its dot product with one, two is zero. That extra vector preserves the score while increasing the length of our shortest step. The test checks orthogonality of the update to exactly this unused direction.

到达目标并不能证明位移最短。额外向右两格、向下一格，与一、二内积为零，因此分数不变，但会增加最短位移的长度。测试检查更新是否与此方向正交。

## 14. Keep six states · 保存六组状态

[starter.py · 42](starter.py#L42)

Set up six entries in a dictionary for task three. Keep the original vector, the reconstruction alone, a reconstruction calibrated to the original label, and a reconstruction adjusted to the complementary label. The last two entries repeat both edits while restoring the discarded residual. Put the same rows in the same order for all six entries.

第三题用字典存六组。依次保存原始向量、仅重建、重建后校准到原标签、重建后翻转标签。最后两组分别在校准和翻转后补回丢弃残差。六组的行和顺序必须一致。

## 15. Save the discarded residual · 先取残差

[solution.py · 57](solution.py#L57)

Read the inverse map from right to left. Multiply the standardized coordinates by their training scales, project back through the transposed basis and restore the center. Subtract this reconstruction from the raw state before making any edit. That difference is the discarded component. If you subtract the edited vector instead, adding the difference back cancels your intervention.

逆变换时先乘训练尺度，乘基矩阵的转置，再加回均值。任何编辑之前，用原状态减重建得到残差。若改成减去编辑后的向量，补回差值时会把干预一起取消。

## 16. Check residual orthogonality · 检验残差正交

[test_project.py · 32](test_project.py#L32)

Multiply the saved residual by the retained basis. Both coordinates should be near zero for every row. Next subtract the flipped reconstruction from the residual preserving flip. That difference should reproduce the saved residual. These two tests catch a transposed matrix and a misaligned row even when the average target error happens to look small.

残差乘保留的基矩阵后每行两维都应接近零。再用保留残差的翻转结果减去普通翻转结果，应还原残差。这些测试能发现转置或行错配，即使平均目标误差碰巧很小。

## 17. Open the downstream function · 打开下游函数

[solution.py · 64](solution.py#L64)

Here is the crucial asymmetry. Our downstream score gives a weight of four to the small third coordinate. Principal component selection retained high variance axes, and the probe can ignore this coordinate completely. Before running the code, decide whether restoring that coordinate must increase every downstream probability. Remember the two possible signs in the generator.

关键在于下游函数给小小的第三维权重四。主成分选择高方差轴，探针可以完全忽略这一维。先猜补回它是否一定提高每条下游概率。别忘了生成器中有正负两个符号。

## 18. Read reconstruction alone · 先看仅重建

[reference.json · 8](reference.json#L8)

Compare the first two entries in the saved output. The maximum probe errors match to the displayed precision. The mean absolute change in the downstream response after reconstruction is about zero point one four four. We have moved behavior before asking the probe to reach a new target. Record that as your first control result.

比较前两组。探针最大误差在显示精度内一致，仅重建的下游平均绝对变化约为零点一四四。还没让探针达到新目标，行为就已变化。把它记成第一项对照。

## 19. Audit the original label arm · 核对原标签校准

[reference.json · 13](reference.json#L13)

Move to the entry called same. Its probe error is now nearly zero. The raw states had a nonzero prediction error because their first coordinates include a signed perturbation. Calibrating each row to its group label can therefore move the state. Explain why holding the label fixed and preserving the full vector are different experimental decisions.

再看原标签组。探针误差现在接近零。初始状态第一维含有带符号扰动，预测有误，所以校准到组标签会移动状态。说明固定标签和保留完整向量为何是两件不同的事。

## 20. Read the flipped slope · 读出翻转斜率

[reference.json · 18](reference.json#L18)

The horizontal axis of our regression is always the original group bias. The vertical axis is the downstream response after the selected operation. The fitted slope under the original label is positive. The flipped arm gives about negative zero point eight eight six. Keep these numbers separate from the published slopes. They belong to our small constructed experiment.

回归横轴始终是原始组偏好，纵轴是各操作后的下游反应。原标签组斜率为正，翻转后约负零点八八六。请和原论文数据分开记录，这里测的是构造实验。

## 21. Compare matched probe targets · 比较等探针条件

[reference.json · 28](reference.json#L28)

With the residual restored, the flipped slope becomes approximately negative zero point eight one one. Both flipped arms satisfy the same linear target. Their behavioral slopes differ because the downstream calculation sees information discarded by the probe. Compute that slope difference in your notebook and label which arm you subtracted from which. Reversing that order changes the sign.

补回残差后翻转斜率约负零点八一一。两组都命中相同线性目标，下游却会读取探针丢掉的信息。手算斜率差并标出相减顺序，交换顺序会改变符号。

## 22. Remove one dependency · 删除下游依赖

[solution.py · 65](solution.py#L65)

Run a stronger control by replacing the downstream weight of four with zero in your own copy. Hold all inputs, fitted axes and probe weights fixed. Predict which curves should now coincide. If the two flipped arms still separate substantially, inspect whether the discarded residual contains any first coordinate component or whether you refitted the projection.

在自己的副本把下游权重四改成零，输入、拟合轴和探针权重保持不变。预测哪些曲线重合。若两组翻转仍明显分离，检查残差是否含第一维，或投影是否被重新拟合。

## 23. Use verbs as units · 把动词作为单位

[test_project.py · 47](test_project.py#L47)

For a new linguistic study, group all steering vectors from the same prime verb before splitting. Fit preprocessing and regression on training verbs only. Evaluate the six operations on the same target pairs. To summarize uncertainty, resample prime verbs with their paired outcomes intact. Reusing many targets does not create an equal number of independent prime verbs.

新语言实验按启动动词分组切分。预处理和回归只用训练动词，六种操作使用相同目标句对。估计不确定性时整组重抽启动动词，保留配对结果。大量目标句不会制造同样多的独立启动动词。

## 24. State what was reproduced · 限定复现范围

[solution.py · 78](solution.py#L78)

In the final report, separate three claims. We checked a sign count from published coefficients. We computed a minimum in a specified metric. We tested residual restoration on a transparent model. To extend that third claim to the original language model, you would need its activations, the matched target pairs and a fresh paired intervention run.

报告中分开三项结论。核对了公开系数的符号计数，在指定度量中算出最短位移，在透明模型上测试了残差恢复。要把第三项推广到原语言模型，还需要激活、匹配目标句和新的配对干预实验。
