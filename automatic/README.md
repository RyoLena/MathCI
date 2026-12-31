# 让 MathCI 从推导中选择检查项

[57 项自动触发与 114 个正反例](coverage/report.md) · [Nav2 两轮盲测及补测](盲测结论.md)

Agent 写出数学对象、适用前提和推导过程，按正常的数学记号写下结论。工具根据表达式结构、参数顺序、矩阵维度、符号名称和标题选择检查项，报告列出每项的触发原因。无需提交性质名、模板编号、预期结果或测试数据。

## 先看一个真实的求解结果

[输入文件](inputs/AGV.estimate.md) 的全部内容如下。

```text
# 纵向误差观测
h(tau,b) = [v1*tau+b, v2*tau+b]
J = [[v1,1],[v2,1]]
```

工具按 `tau,b` 的顺序核对了雅可比的四个元素，还独立检查了雅可比的秩和观测映射的单射性。雅可比写对了。求解器同时发现，取 `v1=v2=0` 时，`(tau,b)=(0,0)` 和 `(-1,0)` 都给出 `[0,0]`。这组观测不足以保证唯一识别两个参数。

[第二份输入](inputs/AGV.excited.md) 只多了一行 `假设: v1 != v2`。这时两项诊断都得到证明。实际使用时，只有观测确实满足该前提才能引用这个结果。即使两速度不同，也没有证明速度很接近时对测量噪声足够稳健。

在工作区根目录执行以下命令，只读预览不会写入日常库。

```powershell
.\mathci.cmd review .\automatic\inputs\AGV.estimate.md
.\mathci.cmd review .\automatic\inputs\AGV.excited.md
.\mathci.cmd --json review .\automatic\inputs\SLAM.badSign.md
```

## 日常提交

每份推导使用一个 UTF-8 Markdown 文件，一行一条公式。建议给文件起稳定的英文名，如 `Pose.offset.md`。也可用独立的一行 `编号: Pose.offset` 指定编号。文件改名时保留编号才能更新原有版本。以下示例引用日常库中的刚体速度关系。

```text
# 由横向速度反求后轴偏移
编号: Pose.offset
引用: M2.rigid
假设: w != 0
estimate = vy / w
estimate == a
```

```powershell
.\mathci.cmd review .\Pose.offset.md
.\mathci.cmd submit .\Pose.offset.md
.\mathci.cmd show Pose.offset
.\mathci.cmd history Pose.offset
```

- `review` 只返回当前条目的结果，退出码 0 代表必检通过。用 `--json` 读取 `checks`、`unresolved` 和反例。要看诊断，检查每项的 `required` 和 `status`。
- `submit` 保存解析后的草稿，重验受影响的引用链。上游失败时，下游会被阻塞，保留旧发布版本。修正后以同一编号重新提交。该命令退出码反映整个库。修改原始 Markdown 后需要重新提交。
- 若已有 JSON 流程，可用 `{"id":"Demo.obs","title":"观测","derivation":["h(x)=x^2","J=[[2*x]]"]}`。也兼容原有的 `let` 和 `claims`。

## 怎样写推导

- 只把真实的已知条件写进 `假设`。一个文件的前提适用于全篇。多条用中文分号分开。未声明的输入默认按实数处理。可写 `变量: x, y, d` 固定输入集合，以发现名称拼错。
- 新符号第一次出现在等号左侧时通常是定义。要明确表达待证等式可写 `==`。用 `*` 表示乘法，`^` 表示幂，`@` 表示矩阵乘法，`.T` 表示转置。矩阵按行写作 `[[1,0],[0,1]]`。支持部分 LaTeX。
- 函数括号内写自变量及顺序，其他量视作固定参数。多个函数可写 `J_r`、`grad_loss` 来区分各自的导数。上游数组的标量分量从 1 开始编号，如 `R_1_2`。
- 可直接写数学结论，如 `h 是单射`。这会把唯一性变成必须证明的命题。即使没有这句话，函数结构也会触发相应诊断。

## 自动选择的范围

| 层级 | 推导中的线索 | 自动核验内容举例 |
|---|---|---|
| L1 | 前提、定义、分式、限幅 | 前提是否矛盾、分母能否为零、限幅上下界是否合法 |
| L1 | 等式、不等式、连等式、矩阵运算 | 核对维度和逐分量关系，各行独立验证 |
| L2 | 参数化观测、残差、损失函数，配合 J、grad、H | 独立求导核对雅可比、梯度、海森矩阵或高斯牛顿正规矩阵，探测退化与非唯一性 |
| L2 | R、T、quaternion、weights | 正交性、行列式、齐次末行、单位范数、概率非负与归一化 |
| L2 | P、F、Q、P_next 等 | 协方差的对称半正定性、线性预测是否遗漏过程噪声等 |
| L2 | clip、w_next、rate_max、dt、guard_ 开头的分支 | 限幅、离散变化率、分支覆盖与互斥 |
| L2 | 带大 O 余项的标量展开 | 核对零点处指定阶数以下的导数 |
| L2 | A、null_vector、D_inv、B、H、S 等 | 零空间方向、对称性、正交性、分块消元 |
| L2 | J_outer、J_inner、J_total、r_star、errors、mse | 复合映射导数、无约束最小二乘驻点、均方误差 |
| L2 | R @ u、delta 与 distance、a 与 b 及 cross_product | 向量模长、欧氏距离、叉积 |
| L2 | x_next 和已声明区间、V 与 V_next | 区间不变性、候选李雅普诺夫函数下降 |
| L2 | guard_drive 和 requires_drive、expired、elapsed、limit | 进入状态的必要条件、超时启停及边界 |
| L2 | t_enter、t_exit、min_dwell，或 stamp、now、max_age | 驻留时长、数据新鲜度 |
| L2 | timestamps、total 和 counts、period 与 work、jitter、deadline | 事件顺序、计数守恒、轮询最坏延迟 |

**怎样看 VERIFIED**　只表示已识别的必检命题在所列前提下成立。附加诊断不成立会展示反例，不会单独阻止正确的推导发布。例如函数不一定可逆，但仍可有正确的雅可比。对模型本身要依赖的结论，必须在推导中写清楚。

**哪些情况会暂停发布**　反例或矛盾前提会产生 FAILED。无法解释的推导行、仅有普通定义而没有独立可核验结论、必检求解超时等会产生 UNKNOWN。缺少可用上游会产生 BLOCKED。

**适用边界**　57 种性质都有自动触发路径，识别依赖公式结构和符号约定，例如 R 可能代表旋转或观测噪声，务必核对报告的触发原因。三角函数目前主要用于独立角度的单位圆代数关系，暂不支持对该角度求导。物理建模是否合适、配置是否生效、仿真表现和现场安全不属于这两层的验证结果。

**长文档初筛**　运行 `.\mathscan.cmd 模型.md 新目录`。它会对相邻公式尝试配对，并从分母、根号、对数和部分反三角函数中提取必要条件。LaTeX cases 各支按并列条件检查互斥、完备、分支内除数非零，能解析输出时还会寻找同一输入对应不同输出的见证。初筛不自动发布。章节外的前提可能已排除反例，未判定片段也不能算通过。

## 隔离示例与复验

[11 份输入](inputs/) · [完整核验报告](demo/report.md) · [推导识别逻辑](../autocheck.py) · [回归测试](../test_autocheck.py)

这批示例中 6 份必检通过，4 份被反例拦截，1 份无法判定。错误分别为零速分支重叠、协方差传播遗漏 Q、展开余项阶数错误和雅可比符号错误。由旋转矩阵推断车辆一定不侧滑的文字结论被保留为未解释项。示例库独立于日常库，整库检查预期返回 1。

```powershell
.\mathci.cmd --lib automatic/demo check
.\.venv\Scripts\python.exe -X utf8 -m unittest discover
```
