# MathCI 数学性质库

日常提交建议使用 [MathCI 自动核验](../automatic/README.md)。57 种性质都有自动触发路径，[逐项验收记录](../automatic/coverage/report.md) 列出了各项的触发原因。下方接口供单独指定模板、补充专项检查或重放历史问题使用。

这里的 57 种性质是可复用的问题模板。给出模型、参数域和性质名后，编译器为模型构造具体命题。原有的[基础推导库](../library/基础推导索引.md)可以通过 uses 引用。工具读取已经通过且没有过期的依赖，保存父版本和内容摘要。每次运行都是独立快照，输入或依赖变化后用新目录重跑。

[全部正反例](examples.json) · [114 条实测结果](validation/report.md) · [编译器](../mathprops.py) · [B8 的 17 个问题](../B8/checks.json)

## 快速使用

在工作区根目录执行。

```powershell
.\mathprops.cmd B8\checks.json review_b8
.\mathscan.cmd 模型.md review_doc
```

第一条命令会碰到有反例的命题，因此退出码为 1。全部通过时为 0。输出 report.md 和 proofs.json。第二条为文档初筛，退出码 0 表示扫描完成。Markdown 支持嵌入下列 mathprops 代码块，也可以把其中的 JSON 保存为独立文件。

```mathprops
{
  "id": "Demo.estimate",
  "kind": "injective",
  "vars": ["a", "b", "v", "w"],
  "params": ["a", "b"],
  "f": ["a*v+b", "a*w+b"],
  "assume": ["v!=w"]
}
```

这个例子问两次观测能否区分两个参数。工具复制未知参数，保持输入速度相同，检查是否存在两组参数使全部输出相同。去掉 v≠w 条件可找到退化反例。这里的“保持输入速度相同”指两套参数共用同一对实验输入。

## 给 Agent 的录入约定

- 先列清观测、参数、坐标系、单位、有效域。为每个问题指定 kind。把输入定义填入 vars、let、assume、uses。不要把想验证的性质当作假设。直接重复的前提单列在 given，不能独立获得通过标记。
- 数值常量推荐整数或十进制、分数字符串。A 等矩阵按行写，f、z、wrt、args 为一维数组。单个矩阵最大 12×12，部分类型限二维或三维。计算过大、符号不支持、超时都可能返回 UNKNOWN。
- FAILED 的 reason 可能是 counterexample、domain 或 inconsistent。前提矛盾和定义域不完整不能直接算模型物理错误。无量纲、统计分布、浮点稳定性、采样真实性需另核。properties 中的结果不会自动发布到日常库。
- 普通 Markdown 自动识别部分显式矩阵、单变量函数、相关系数、分母、时间参数和已有旋转类规则。其余性质需要 Agent 按模板给出模型。含有复合控制条件、隐式假设的句子不能仅凭关键词判定。
- pd 和 psd 要求对称，验证任意方向上的二次型。rotation 还检查行列式为 +1。full_rank 检查列零空间。convex 检查 Hessian 半正定，推到全局凸性需要适当的凸定义域与光滑性。monotone 检查各偏导非负，跨不连通定义域的全局单调性需另核。taylor 检查有理余项在指定点的前若干阶导数。
- covariance、joseph 检查矩阵等式，不代替对输入协方差的 psd 检查。invariant 是一步区间保持。partition、coverage、exclusion 对给定守卫和输入域生效。没有自动遍历任意程序的全部状态。
- 对 AGV 使用车头 x 正向、车左 y 正向、逆时针为正。brake 仅适用于非负初速、固定延迟和恒定减速度幅值。periodic 用一整轮相位加处理与抖动上界。lyapunov 需独立保证第一个参数确为状态距原点的非负度量。

## 性质索引

| kind | 性质 | 参数或 args 顺序 |
|---|---|---|
| symmetric | 对称矩阵 | A |
| skew | 反对称矩阵 | A |
| pd | 严格正定 | A |
| psd | 半正定 | A |
| orthogonal | 正交矩阵 | A |
| rotation | 旋转矩阵 SO(2)/SO(3) | A |
| rigid | 齐次刚体变换 SE(2)/SE(3) | A |
| inverse | 矩阵互逆 | A、B |
| full_rank | 满列秩与线性可辨识性 | A |
| null | 给定零空间方向 | A、z |
| covariance | 线性协方差传播 FPFᵀ+Q | F、P、Q、A |
| joseph | Joseph 协方差更新 | P、K、H、R、A |
| normal | 高斯牛顿矩阵 JᵀJ | J、A |
| jacobian | 雅可比与梯度 | wrt、f、A |
| hessian | 海森矩阵 | wrt、f、A |
| convex | 海森矩阵半正定 | wrt、f |
| taylor | 指定点的余项阶数 | wrt、f、at、order |
| monotone | 非负一阶导数 | wrt、f |
| domain | 实数定义域 | f |
| range | 值域上下界 | f、lo、hi |
| nonnegative | 非负性 | f |
| bounded_rate | 离散变化率界 | 旧值、新值、速率界、时间步长 |
| invariant | 一步后仍在区间内 | state、lo、hi、f |
| contraction | 相对原点严格收缩 | 旧值、新值 |
| injective | 参数反演唯一性 | params、f |
| unit | 单位向量或单位四元数 | f |
| norm | 模长守恒 | f、z |
| simplex | 归一化非负权重 | f |
| ess | 有效样本量公式与界 | f、value |
| twist | 平面刚体偏移速度 | vx、vy、偏移 a、偏移 b、ω、参考点 vx、参考点 vy |
| diff_drive | 差速底盘轮速一致性 | 左轮线速、右轮线速、轮距、纵速、ω |
| ackermann | 单轨无侧滑约束 | v、ω、轴距、转角正切 |
| curvature | 最小转弯半径约束 | v、ω、最小半径 |
| euler | 平面刚体步首欧拉积分 | v、ω、纵向偏移、cosθ、sinθ、dt、Δx、Δy、Δθ |
| projection | 针孔重投影 | X、Y、Z、fx、fy、cx、cy、u、v |
| plane | 点到平面残差 | 点差三分量、法向三分量、残差 |
| scale | 投影正尺度不变性 | params、f |
| gain | 标量卡尔曼增益 | P、H、R、K |
| schur | 分块消元 | H、D、B、Dinv、A |
| stationary | 正规方程 Jᵀr=0 | J、r |
| brake | 匀减速与纯延迟停车距离 | 非负初速、延迟、减速度幅值、距离上界 |
| distance | 欧氏距离平方 | f、value |
| equality | 表达式一致性 | f、z |
| lyapunov | 离散李雅普诺夫函数严格下降 | 距原点度量、旧 V、新 V |
| chain | 矩阵链式法则 | inner、outer、A |
| mse | 均方误差 | f、value |
| cross | 三维向量叉积 | 左向量、右向量、结果，各三分量 |
| coverage | 守卫完备性 | guards |
| exclusion | 守卫互斥性 | guards |
| partition | 守卫互斥且完备 | guards |
| implication | 转移前置条件蕴含 | when、must |
| dwell | 持续时间下界 | 起点、终点、最短持续时间 |
| freshness | 观测新鲜度 | 观测时间、当前时间、最大年龄 |
| periodic | 周期轮询最坏相位响应上界 | 周期、执行、抖动、期限 |
| balance | 非负计数守恒 | 总量及各分项 |
| timeout | 非正超时停用与正超时边界 | 门限、已过时长，另给 trigger |
| ordered | 事件时间有序 | 按顺序给出时刻 |
