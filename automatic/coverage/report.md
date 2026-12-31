# 逐项自动选择验收

[完整输入、命题与反例](results.json)
每项各一组正例与反例。求解器只收到 input，目标性质和预期结果留在测试端。表格统计对应子项，诊断不一定影响整篇发布。正反例是构造的回归测试，不能用于估算真实文档的检出率。

| 性质 | 输入正例 | 输入反例 | 触发原因 |
|---|---|---|---|
| 对称矩阵 (symmetric) | VERIFIED | FAILED | 方阵与转置是否一致 |
| 反对称矩阵 (skew) | VERIFIED | FAILED | 叉乘矩阵应反对称 |
| 严格正定 (pd) | VERIFIED | FAILED | 协方差是否额外满足严格正定 |
| 半正定 (psd) | VERIFIED | FAILED | 协方差矩阵应对称、半正定 |
| 正交矩阵 (orthogonal) | VERIFIED | FAILED | 方阵列向量是否构成标准正交组 |
| 旋转矩阵 SO(2)/SO(3) (rotation) | VERIFIED | FAILED | 旋转矩阵应正交且行列式为 +1 |
| 齐次刚体变换 SE(2)/SE(3) (rigid) | VERIFIED | FAILED | 齐次刚体变换应有正确末行及合法旋转块 |
| 矩阵互逆 (inverse) | VERIFIED | FAILED | 逆矩阵应满足两侧乘积均为单位阵 |
| 满列秩与线性可辨识性 (full_rank) | VERIFIED | FAILED | 参数到输出的雅可比是否处处满列秩 |
| 给定零空间方向 (null) | VERIFIED | FAILED | 检查候选不可观方向非零且被矩阵映为零 |
| 线性协方差传播 FPFᵀ+Q (covariance) | VERIFIED | FAILED | 线性预测的协方差传播，假设过程噪声不相关 |
| Joseph 协方差更新 (joseph) | VERIFIED | FAILED | 线性观测更新，与 Joseph 形式对照 |
| 高斯牛顿矩阵 JᵀJ (normal) | VERIFIED | FAILED | 残差模型的高斯牛顿近似 JᵀJ，区别于精确二阶导 |
| 雅可比与梯度 (jacobian) | VERIFIED | FAILED | 对 r 按参数声明顺序逐分量求导并核对 |
| 海森矩阵 (hessian) | VERIFIED | FAILED | 对标量目标自动求二阶导数 |
| 海森矩阵半正定 (convex) | VERIFIED | FAILED | 目标函数的海森矩阵是否半正定 |
| 指定点的余项阶数 (taylor) | VERIFIED | FAILED | 从大 O 余项提取阶数，逐项检查零点导数 |
| 非负一阶导数 (monotone) | VERIFIED | FAILED | 标量函数的一阶导数是否非负 |
| 实数定义域 (domain) | VERIFIED | FAILED | 检查输入域和定义是否合法 |
| 值域上下界 (range) | VERIFIED | FAILED | 由同名上下界检查输出范围 |
| 非负性 (nonnegative) | VERIFIED | FAILED | 方差、误差平方或距离的非负性 |
| 离散变化率界 (bounded_rate) | VERIFIED | FAILED | 比较离散更新与标称双向变化率界，需核实加减速是否相同 |
| 一步后仍在区间内 (invariant) | VERIFIED | FAILED | 根据输入区间检查递推后是否越界 |
| 相对原点严格收缩 (contraction) | VERIFIED | FAILED | 检查一步更新是否向零收缩 |
| 参数反演唯一性 (injective) | VERIFIED | FAILED | 同一观测能否由不同参数产生 |
| 单位向量或单位四元数 (unit) | VERIFIED | FAILED | 作为姿态使用的四元数应满足单位模 |
| 模长守恒 (norm) | VERIFIED | FAILED | 检查矩阵作用是否保持向量模长 |
| 归一化非负权重 (simplex) | VERIFIED | FAILED | 归一化概率应非负且总和为 1 |
| 有效样本量公式与界 (ess) | VERIFIED | FAILED | 由归一化权重复核有效样本量及上下界 |
| 平面刚体偏移速度 (twist) | VERIFIED | FAILED | 任意平面刚体点满足速度平移公式 |
| 差速底盘轮速一致性 (diff_drive) | VERIFIED | FAILED | 轮速应能从差速运动学反推 |
| 单轨无侧滑约束 (ackermann) | VERIFIED | FAILED | 单轨模型，t 表示转角正切 |
| 最小转弯半径约束 (curvature) | VERIFIED | FAILED | 输出角速度应受速度和最小转弯半径共同限制 |
| 平面刚体步首欧拉积分 (euler) | VERIFIED | FAILED | 检查步首速度积分和偏移点旋转贡献 |
| 针孔重投影 (projection) | VERIFIED | FAILED | 无畸变针孔投影与可见深度 |
| 点到平面残差 (plane) | VERIFIED | FAILED | 单位法向量下点差的法向投影 |
| 投影正尺度不变性 (scale) | VERIFIED | FAILED | 三维点的投影是否保留正尺度不变性 |
| 标量卡尔曼增益 (gain) | VERIFIED | FAILED | 标量线性观测的卡尔曼增益，P 为先验方差 |
| 分块消元 (schur) | VERIFIED | FAILED | 分块系统消元结果及被消元块求逆 |
| 正规方程 Jᵀr=0 (stationary) | VERIFIED | FAILED | 无约束最小二乘驻点需满足 Jᵀr=0，普通残差不要求驻点 |
| 匀减速与纯延迟停车距离 (brake) | VERIFIED | FAILED | 纯延迟与恒定减速下的停车距离下界 |
| 欧氏距离平方 (distance) | VERIFIED | FAILED | 欧氏距离非负且平方为分量平方和 |
| 表达式一致性 (equality) | VERIFIED | FAILED | 检查推导中的数学关系 |
| 离散李雅普诺夫函数严格下降 (lyapunov) | VERIFIED | FAILED | 候选能量在原点为零，在其余状态严格下降并保持非负 |
| 矩阵链式法则 (chain) | VERIFIED | FAILED | 复合映射应按外层乘内层的顺序传播雅可比 |
| 均方误差 (mse) | VERIFIED | FAILED | 残差平方和除以分量数 |
| 三维向量叉积 (cross) | VERIFIED | FAILED | 三维向量右手叉积各分量应一致 |
| 守卫互斥且完备 (partition) | VERIFIED | FAILED | 分支整体是否形成互斥且完备的划分 |
| 守卫完备性 (coverage) | VERIFIED | FAILED | 同一输入是否至少触发一个分支 |
| 守卫互斥性 (exclusion) | VERIFIED | FAILED | 同一输入是否可能触发多个分支 |
| 转移前置条件蕴含 (implication) | VERIFIED | FAILED | 检查转移条件能否保证进入该状态所需前提 |
| 持续时间下界 (dwell) | VERIFIED | FAILED | 停留时间需达到最小驻留时长 |
| 观测新鲜度 (freshness) | VERIFIED | FAILED | 数据时间戳不得来自未来或超出容限 |
| 周期轮询最坏相位响应上界 (periodic) | VERIFIED | FAILED | 响应上界需计入一整个轮询周期、处理耗时和抖动 |
| 非负计数守恒 (balance) | VERIFIED | FAILED | 分项计数非负且合计等于总数 |
| 非正超时停用与正超时边界 (timeout) | VERIFIED | FAILED | 非正限值停用，正限值在达到时触发 |
| 事件时间有序 (ordered) | VERIFIED | FAILED | 事件序列的时间戳应非递减 |
