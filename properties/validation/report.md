# 数学性质验证

[输入、依赖和证明记录](proofs.json)

| 编号 | 性质 | 结果 |
|---|---|---|
| Good.symmetric | 对称矩阵 | VERIFIED |
| Bad.symmetric | 对称矩阵 | FAILED |
| Good.skew | 反对称矩阵 | VERIFIED |
| Bad.skew | 反对称矩阵 | FAILED |
| Good.pd | 严格正定 | VERIFIED |
| Bad.pd | 严格正定 | FAILED |
| Good.psd | 半正定 | VERIFIED |
| Bad.psd | 半正定 | FAILED |
| Good.orthogonal | 正交矩阵 | VERIFIED |
| Bad.orthogonal | 正交矩阵 | FAILED |
| Good.rotation | 旋转矩阵 SO(2)/SO(3) | VERIFIED |
| Bad.rotation | 旋转矩阵 SO(2)/SO(3) | FAILED |
| Good.rigid | 齐次刚体变换 SE(2)/SE(3) | VERIFIED |
| Bad.rigid | 齐次刚体变换 SE(2)/SE(3) | FAILED |
| Good.inverse | 矩阵互逆 | VERIFIED |
| Bad.inverse | 矩阵互逆 | FAILED |
| Good.full_rank | 满列秩与线性可辨识性 | VERIFIED |
| Bad.full_rank | 满列秩与线性可辨识性 | FAILED |
| Good.null | 给定零空间方向 | VERIFIED |
| Bad.null | 给定零空间方向 | FAILED |
| Good.covariance | 线性协方差传播 FPFᵀ+Q | VERIFIED |
| Bad.covariance | 线性协方差传播 FPFᵀ+Q | FAILED |
| Good.joseph | Joseph 协方差更新 | VERIFIED |
| Bad.joseph | Joseph 协方差更新 | FAILED |
| Good.normal | 高斯牛顿矩阵 JᵀJ | VERIFIED |
| Bad.normal | 高斯牛顿矩阵 JᵀJ | FAILED |
| Good.jacobian | 雅可比与梯度 | VERIFIED |
| Bad.jacobian | 雅可比与梯度 | FAILED |
| Good.hessian | 海森矩阵 | VERIFIED |
| Bad.hessian | 海森矩阵 | FAILED |
| Good.convex | 海森矩阵半正定 | VERIFIED |
| Bad.convex | 海森矩阵半正定 | FAILED |
| Good.taylor | 指定点的余项阶数 | VERIFIED |
| Bad.taylor | 指定点的余项阶数 | FAILED |
| Good.monotone | 非负一阶导数 | VERIFIED |
| Bad.monotone | 非负一阶导数 | FAILED |
| Good.domain | 实数定义域 | VERIFIED |
| Bad.domain | 实数定义域 | FAILED |
| Good.range | 值域上下界 | VERIFIED |
| Bad.range | 值域上下界 | FAILED |
| Good.nonnegative | 非负性 | VERIFIED |
| Bad.nonnegative | 非负性 | FAILED |
| Good.bounded_rate | 离散变化率界 | VERIFIED |
| Bad.bounded_rate | 离散变化率界 | FAILED |
| Good.invariant | 一步后仍在区间内 | VERIFIED |
| Bad.invariant | 一步后仍在区间内 | FAILED |
| Good.contraction | 相对原点严格收缩 | VERIFIED |
| Bad.contraction | 相对原点严格收缩 | FAILED |
| Good.injective | 参数反演唯一性 | VERIFIED |
| Bad.injective | 参数反演唯一性 | FAILED |
| Good.unit | 单位向量或单位四元数 | VERIFIED |
| Bad.unit | 单位向量或单位四元数 | FAILED |
| Good.norm | 模长守恒 | VERIFIED |
| Bad.norm | 模长守恒 | FAILED |
| Good.simplex | 归一化非负权重 | VERIFIED |
| Bad.simplex | 归一化非负权重 | FAILED |
| Good.ess | 有效样本量公式与界 | VERIFIED |
| Bad.ess | 有效样本量公式与界 | FAILED |
| Good.twist | 平面刚体偏移速度 | VERIFIED |
| Bad.twist | 平面刚体偏移速度 | FAILED |
| Good.diff_drive | 差速底盘轮速一致性 | VERIFIED |
| Bad.diff_drive | 差速底盘轮速一致性 | FAILED |
| Good.ackermann | 单轨无侧滑约束 | VERIFIED |
| Bad.ackermann | 单轨无侧滑约束 | FAILED |
| Good.curvature | 最小转弯半径约束 | VERIFIED |
| Bad.curvature | 最小转弯半径约束 | FAILED |
| Good.euler | 平面刚体步首欧拉积分 | VERIFIED |
| Bad.euler | 平面刚体步首欧拉积分 | FAILED |
| Good.projection | 针孔重投影 | VERIFIED |
| Bad.projection | 针孔重投影 | FAILED |
| Good.plane | 点到平面残差 | VERIFIED |
| Bad.plane | 点到平面残差 | FAILED |
| Good.scale | 投影正尺度不变性 | VERIFIED |
| Bad.scale | 投影正尺度不变性 | FAILED |
| Good.gain | 标量卡尔曼增益 | VERIFIED |
| Bad.gain | 标量卡尔曼增益 | FAILED |
| Good.schur | 分块消元 | VERIFIED |
| Bad.schur | 分块消元 | FAILED |
| Good.stationary | 正规方程 Jᵀr=0 | VERIFIED |
| Bad.stationary | 正规方程 Jᵀr=0 | FAILED |
| Good.brake | 匀减速与纯延迟停车距离 | VERIFIED |
| Bad.brake | 匀减速与纯延迟停车距离 | FAILED |
| Good.distance | 欧氏距离平方 | VERIFIED |
| Bad.distance | 欧氏距离平方 | FAILED |
| Good.equality | 表达式一致性 | VERIFIED |
| Bad.equality | 表达式一致性 | FAILED |
| Good.lyapunov | 离散李雅普诺夫函数严格下降 | VERIFIED |
| Bad.lyapunov | 离散李雅普诺夫函数严格下降 | FAILED |
| Good.chain | 矩阵链式法则 | VERIFIED |
| Bad.chain | 矩阵链式法则 | FAILED |
| Good.mse | 均方误差 | VERIFIED |
| Bad.mse | 均方误差 | FAILED |
| Good.cross | 三维向量叉积 | VERIFIED |
| Bad.cross | 三维向量叉积 | FAILED |
| Good.coverage | 守卫完备性 | VERIFIED |
| Bad.coverage | 守卫完备性 | FAILED |
| Good.exclusion | 守卫互斥性 | VERIFIED |
| Bad.exclusion | 守卫互斥性 | FAILED |
| Good.partition | 守卫互斥且完备 | VERIFIED |
| Bad.partition | 守卫互斥且完备 | FAILED |
| Good.implication | 转移前置条件蕴含 | VERIFIED |
| Bad.implication | 转移前置条件蕴含 | FAILED |
| Good.dwell | 持续时间下界 | VERIFIED |
| Bad.dwell | 持续时间下界 | FAILED |
| Good.freshness | 观测新鲜度 | VERIFIED |
| Bad.freshness | 观测新鲜度 | FAILED |
| Good.periodic | 周期轮询最坏相位响应上界 | VERIFIED |
| Bad.periodic | 周期轮询最坏相位响应上界 | FAILED |
| Good.balance | 非负计数守恒 | VERIFIED |
| Bad.balance | 非负计数守恒 | FAILED |
| Good.timeout | 非正超时停用与正超时边界 | VERIFIED |
| Bad.timeout | 非正超时停用与正超时边界 | FAILED |
| Good.ordered | 事件时间有序 | VERIFIED |
| Bad.ordered | 事件时间有序 | FAILED |

## Good.symmetric
4 条结论的否定均不可满足

~~~text
['(2)==(2)', '(1)==(1)', '(1)==(1)', '(2)==(2)']


~~~

## Bad.symmetric
存在满足前提且使结论为假的输入

~~~text
['(0)==(0)', '(1)==(-1)', '(-1)==(1)', '(0)==(0)']
(1)==(-1)
{}
~~~

## Good.skew
4 条结论的否定均不可满足

~~~text
['(0)==(-(0))', '(1)==(-(-1))', '(-1)==(-(1))', '(0)==(-(0))']


~~~

## Bad.skew
存在满足前提且使结论为假的输入

~~~text
['(2)==(-(2))', '(1)==(-(1))', '(1)==(-(1))', '(2)==(-(2))']
(2)==(-(2))
{}
~~~

## Good.pd
5 条结论的否定均不可满足

~~~text
['(2)==(2)', '(1)==(1)', '(1)==(1)', '(2)==(2)', '((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((2)*(propAux0)+(1)*(propAux1))+(propAux1)*((1)*(propAux0)+(2)*(propAux1)))>0']


~~~

## Bad.pd
存在满足前提且使结论为假的输入

~~~text
['(1)==(1)', '(1)==(1)', '(1)==(1)', '(1)==(1)', '((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((1)*(propAux0)+(1)*(propAux1))+(propAux1)*((1)*(propAux0)+(1)*(propAux1)))>0']
((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((1)*(propAux0)+(1)*(propAux1))+(propAux1)*((1)*(propAux0)+(1)*(propAux1)))>0
{'propAux0': '-1', 'propAux1': '1'}
~~~

## Good.psd
5 条结论的否定均不可满足

~~~text
['(1)==(1)', '(1)==(1)', '(1)==(1)', '(1)==(1)', '((propAux0)*((1)*(propAux0)+(1)*(propAux1))+(propAux1)*((1)*(propAux0)+(1)*(propAux1)))>=0']


~~~

## Bad.psd
存在满足前提且使结论为假的输入

~~~text
['(1)==(1)', '(2)==(2)', '(2)==(2)', '(1)==(1)', '((propAux0)*((1)*(propAux0)+(2)*(propAux1))+(propAux1)*((2)*(propAux0)+(1)*(propAux1)))>=0']
((propAux0)*((1)*(propAux0)+(2)*(propAux1))+(propAux1)*((2)*(propAux0)+(1)*(propAux1)))>=0
{'propAux0': '-1', 'propAux1': '1'}
~~~

## Good.orthogonal
3 条结论的否定均不可满足

~~~text
['((c)*(c)+(s)*(s))==(1)', '((c)*(-s)+(s)*(c))==(0)', '((-s)*(c)+(c)*(s))==(0)', '((-s)*(-s)+(c)*(c))==(1)']


~~~

## Bad.orthogonal
存在满足前提且使结论为假的输入

~~~text
['((1)*(1)+(0)*(0))==(1)', '((1)*(1)+(0)*(1))==(0)', '((1)*(1)+(1)*(0))==(0)', '((1)*(1)+(1)*(1))==(1)']
((1)*(1)+(0)*(1))==(0)
{'c': '0', 's': '-1', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0'}
~~~

## Good.rotation
4 条结论的否定均不可满足

~~~text
['((c)*(c)+(s)*(s))==(1)', '((c)*(-s)+(s)*(c))==(0)', '((-s)*(c)+(c)*(s))==(0)', '((-s)*(-s)+(c)*(c))==(1)', '(1)*(c)*(c)+(-1)*(-s)*(s)==1']


~~~

## Bad.rotation
存在满足前提且使结论为假的输入

~~~text
['((1)*(1)+(0)*(0))==(1)', '((1)*(0)+(0)*(-1))==(0)', '((0)*(1)+(-1)*(0))==(0)', '((0)*(0)+(-1)*(-1))==(1)', '(1)*(1)*(-1)+(-1)*(0)*(0)==1']
(1)*(1)*(-1)+(-1)*(0)*(0)==1
{'c': '0', 's': '-1', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0'}
~~~

## Good.rigid
7 条结论的否定均不可满足

~~~text
['(0)==(0)', '(0)==(0)', '(1)==(1)', '((c)*(c)+(s)*(s))==(1)', '((c)*(-s)+(s)*(c))==(0)', '((-s)*(c)+(c)*(s))==(0)', '((-s)*(-s)+(c)*(c))==(1)', '(1)*(c)*(c)+(-1)*(-s)*(s)==1']


~~~

## Bad.rigid
存在满足前提且使结论为假的输入

~~~text
['(1)==(0)', '(0)==(0)', '(1)==(1)', '((1)*(1)+(0)*(0))==(1)', '((1)*(0)+(0)*(1))==(0)', '((0)*(1)+(1)*(0))==(0)', '((0)*(0)+(1)*(1))==(1)', '(1)*(1)*(1)+(-1)*(0)*(0)==1']
(1)==(0)
{'c': '0', 's': '-1', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0', 'tx': '0', 'ty': '0', 'ax': '0', 'ay': '0', 'itx': '0', 'ity': '0'}
~~~

## Good.inverse
7 条结论的否定均不可满足

~~~text
['((c)*(c)+(-s)*(-s))==(1)', '((c)*(s)+(-s)*(c))==(0)', '((s)*(c)+(c)*(-s))==(0)', '((s)*(s)+(c)*(c))==(1)', '((c)*(c)+(s)*(s))==(1)', '((c)*(-s)+(s)*(c))==(0)', '((-s)*(c)+(c)*(s))==(0)', '((-s)*(-s)+(c)*(c))==(1)']


~~~

## Bad.inverse
存在满足前提且使结论为假的输入

~~~text
['((c)*(c)+(-s)*(s))==(1)', '((c)*(-s)+(-s)*(c))==(0)', '((s)*(c)+(c)*(s))==(0)', '((s)*(-s)+(c)*(c))==(1)', '((c)*(c)+(-s)*(s))==(1)', '((c)*(-s)+(-s)*(c))==(0)', '((s)*(c)+(c)*(s))==(0)', '((s)*(-s)+(c)*(c))==(1)']
((c)*(c)+(-s)*(s))==(1)
{'c': '0', 's': '-1', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0'}
~~~

## Good.full_rank
1 条结论的否定均不可满足

~~~text
['((1)*(propAux0)+(2)*(propAux1))!=0 or ((1)*(propAux0)+(3)*(propAux1))!=0 or ((0)*(propAux0)+(0)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0']


~~~

## Bad.full_rank
存在满足前提且使结论为假的输入

~~~text
['((1)*(propAux0)+(2)*(propAux1))!=0 or ((2)*(propAux0)+(4)*(propAux1))!=0 or ((3)*(propAux0)+(6)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0']
((1)*(propAux0)+(2)*(propAux1))!=0 or ((2)*(propAux0)+(4)*(propAux1))!=0 or ((3)*(propAux0)+(6)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0
{'propAux0': '2', 'propAux1': '-1'}
~~~

## Good.null
3 条结论的否定均不可满足

~~~text
['((1)*(1)+(1)*(1)+(1)*(1))>0', '(1)*(1)+(-1)*(1)+(0)*(1)==0', '(0)*(1)+(1)*(1)+(-1)*(1)==0']


~~~

## Bad.null
存在满足前提且使结论为假的输入

~~~text
['((1)*(1)+(0)*(0)+(0)*(0))>0', '(1)*(1)+(-1)*(0)+(0)*(0)==0', '(0)*(1)+(1)*(0)+(-1)*(0)==0']
(1)*(1)+(-1)*(0)+(0)*(0)==0
{}
~~~

## Good.covariance
4 条结论的否定均不可满足

~~~text
['(7)==((((1)*(2)+(1)*(1))*(1)+((1)*(1)+(1)*(2))*(1))+(1))', '(3)==((((1)*(2)+(1)*(1))*(0)+((1)*(1)+(1)*(2))*(1))+(0))', '(3)==((((0)*(2)+(1)*(1))*(1)+((0)*(1)+(1)*(2))*(1))+(0))', '(3)==((((0)*(2)+(1)*(1))*(0)+((0)*(1)+(1)*(2))*(1))+(1))']


~~~

## Bad.covariance
存在满足前提且使结论为假的输入

~~~text
['(2)==((((1)*(2)+(1)*(1))*(1)+((1)*(1)+(1)*(2))*(1))+(1))', '(1)==((((1)*(2)+(1)*(1))*(0)+((1)*(1)+(1)*(2))*(1))+(0))', '(1)==((((0)*(2)+(1)*(1))*(1)+((0)*(1)+(1)*(2))*(1))+(0))', '(2)==((((0)*(2)+(1)*(1))*(0)+((0)*(1)+(1)*(2))*(1))+(1))']
(2)==((((1)*(2)+(1)*(1))*(1)+((1)*(1)+(1)*(2))*(1))+(1))
{}
~~~

## Good.joseph
1 条结论的否定均不可满足

~~~text
['(3/4)==(((((1)-((1/2)*(1)))*(2))*((1)-((1/2)*(1))))+(((1/2)*(1))*(1/2)))']


~~~

## Bad.joseph
存在满足前提且使结论为假的输入

~~~text
['(1)==(((((1)-((1/2)*(1)))*(2))*((1)-((1/2)*(1))))+(((1/2)*(1))*(1/2)))']
(1)==(((((1)-((1/2)*(1)))*(2))*((1)-((1/2)*(1))))+(((1/2)*(1))*(1/2)))
{}
~~~

## Good.normal
4 条结论的否定均不可满足

~~~text
['(2)==((1)*(1)+(1)*(1)+(0)*(0))', '(1)==((1)*(1)+(1)*(0)+(0)*(1))', '(1)==((1)*(1)+(0)*(1)+(1)*(0))', '(2)==((1)*(1)+(0)*(0)+(1)*(1))']


~~~

## Bad.normal
存在满足前提且使结论为假的输入

~~~text
['(0)==((1)*(1)+(1)*(1)+(0)*(0))', '(1)==((1)*(1)+(1)*(0)+(0)*(1))', '(-1)==((1)*(1)+(0)*(1)+(1)*(0))', '(0)==((1)*(1)+(0)*(0)+(1)*(1))']
(0)==((1)*(1)+(1)*(1)+(0)*(0))
{}
~~~

## Good.jacobian
6 条结论的否定均不可满足

~~~text
['(fx/Z)==(diff((u),X))', '(0)==(diff((u),Y))', '(-fx*X/Z**2)==(diff((u),Z))', '(0)==(diff((v),X))', '(fy/Z)==(diff((v),Y))', '(-fy*Y/Z**2)==(diff((v),Z))']


~~~

## Bad.jacobian
存在满足前提且使结论为假的输入

~~~text
['(fx/Z)==(diff((u),X))', '(0)==(diff((u),Y))', '(fx*X/Z**2)==(diff((u),Z))', '(0)==(diff((v),X))', '(fy/Z)==(diff((v),Y))', '(-fy*Y/Z**2)==(diff((v),Z))']
(fx*X/Z**2)==(diff((u),Z))
{'X': '-1', 'Y': '0', 'Z': '1', 'dist2': '2', 'fx': '1', 'fy': '1', 'cx': '0', 'cy': '0', 'u': '-1', 'v': '0', 'ux': '1', 'uy': '0', 'uz': '1', 'vx': '0', 'vy': '1', 'vz': '0'}
~~~

## Good.hessian
4 条结论的否定均不可满足

~~~text
['(2)==(diff(diff((x*x+x*y+y*y),x),x))', '(1)==(diff(diff((x*x+x*y+y*y),x),y))', '(1)==(diff(diff((x*x+x*y+y*y),y),x))', '(2)==(diff(diff((x*x+x*y+y*y),y),y))']


~~~

## Bad.hessian
存在满足前提且使结论为假的输入

~~~text
['(0)==(diff(diff((x*x+x*y+y*y),x),x))', '(1)==(diff(diff((x*x+x*y+y*y),x),y))', '(-1)==(diff(diff((x*x+x*y+y*y),y),x))', '(0)==(diff(diff((x*x+x*y+y*y),y),y))']
(0)==(diff(diff((x*x+x*y+y*y),x),x))
{'x': '0', 'y': '0'}
~~~

## Good.convex
5 条结论的否定均不可满足

~~~text
['(diff(diff(((x-y)**2),x),x))==(diff(diff(((x-y)**2),x),x))', '(diff(diff(((x-y)**2),x),y))==(diff(diff(((x-y)**2),y),x))', '(diff(diff(((x-y)**2),y),x))==(diff(diff(((x-y)**2),x),y))', '(diff(diff(((x-y)**2),y),y))==(diff(diff(((x-y)**2),y),y))', '((propAux0)*((diff(diff(((x-y)**2),x),x))*(propAux0)+(diff(diff(((x-y)**2),x),y))*(propAux1))+(propAux1)*((diff(diff(((x-y)**2),y),x))*(propAux0)+(diff(diff(((x-y)**2),y),y))*(propAux1)))>=0']


~~~

## Bad.convex
存在满足前提且使结论为假的输入

~~~text
['(diff(diff((x*x-y*y),x),x))==(diff(diff((x*x-y*y),x),x))', '(diff(diff((x*x-y*y),x),y))==(diff(diff((x*x-y*y),y),x))', '(diff(diff((x*x-y*y),y),x))==(diff(diff((x*x-y*y),x),y))', '(diff(diff((x*x-y*y),y),y))==(diff(diff((x*x-y*y),y),y))', '((propAux0)*((diff(diff((x*x-y*y),x),x))*(propAux0)+(diff(diff((x*x-y*y),x),y))*(propAux1))+(propAux1)*((diff(diff((x*x-y*y),y),x))*(propAux0)+(diff(diff((x*x-y*y),y),y))*(propAux1)))>=0']
((propAux0)*((diff(diff((x*x-y*y),x),x))*(propAux0)+(diff(diff((x*x-y*y),x),y))*(propAux1))+(propAux1)*((diff(diff((x*x-y*y),y),x))*(propAux0)+(diff(diff((x*x-y*y),y),y))*(propAux1)))>=0
{'x': '0', 'y': '0', 'propAux0': '0', 'propAux1': '-1'}
~~~

## Good.taylor
3 条结论的否定均不可满足

~~~text
['(1/(1+x)-(1-x+x**2))==0', '(diff((1/(1+x)-(1-x+x**2)),x))==0', '(diff((diff((1/(1+x)-(1-x+x**2)),x)),x))==0']


~~~

## Bad.taylor
存在满足前提且使结论为假的输入

~~~text
['(1/(1+x)-(1-x+x**2))==0', '(diff((1/(1+x)-(1-x+x**2)),x))==0', '(diff((diff((1/(1+x)-(1-x+x**2)),x)),x))==0', '(diff((diff((diff((1/(1+x)-(1-x+x**2)),x)),x)),x))==0']
(diff((diff((diff((1/(1+x)-(1-x+x**2)),x)),x)),x))==0
{'x': '0'}
~~~

## Good.monotone
1 条结论的否定均不可满足

~~~text
['diff((x**3),x)>=0']


~~~

## Bad.monotone
存在满足前提且使结论为假的输入

~~~text
['diff((x**2),x)>=0']
diff((x**2),x)>=0
{'x': '-1'}
~~~

## Good.domain
1 条结论的否定均不可满足

~~~text
['(w/v)==(w/v)']


~~~

## Bad.domain
定义域不完整或限幅区间无效：v

~~~text
['(w/v)==(w/v)']
(w/v)==(w/v)
{'v': '0', 'w': '0'}
~~~

## Good.range
1 条结论的否定均不可满足

~~~text
['(-1)<=(clip(v,-1,1))<=(1)']


~~~

## Bad.range
存在满足前提且使结论为假的输入

~~~text
['(-1)<=(clip(v,-1,1))<=(0.9)']
(-1)<=(clip(v,-1,1))<=(0.9)
{'v': '2'}
~~~

## Good.nonnegative
1 条结论的否定均不可满足

~~~text
['(loss)>=0']


~~~

## Bad.nonnegative
存在满足前提且使结论为假的输入

~~~text
['(-loss)>=0']
(-loss)>=0
{'a11': '0', 'a12': '0', 'a21': '0', 'a22': '0', 'a31': '0', 'a32': '0', 'b1': '0', 'b2': '0', 'b3': '1', 'x1': '0', 'x2': '0', 'r1': '0', 'j11': '0', 'j12': '0', 'r2': '0', 'j21': '0', 'j22': '0', 'r3': '-1', 'j31': '0', 'j32': '0', 'loss': '1/2', 'g1': '0', 'g2': '0', 'H11': '0', 'H12': '0', 'H22': '0', 't1': '0', 't2': '0'}
~~~

## Good.bounded_rate
3 条结论的否定均不可满足

~~~text
['(0.1)>0', '(1)>=0', 'abs((clip(u,x-0.1,x+0.1))-(x))<=(1)*(0.1)']


~~~

## Bad.bounded_rate
存在满足前提且使结论为假的输入

~~~text
['(0.1)>0', '(1)>=0', 'abs((u)-(x))<=(1)*(0.1)']
abs((u)-(x))<=(1)*(0.1)
{'x': '-2', 'u': '0'}
~~~

## Good.invariant
1 条结论的否定均不可满足

~~~text
['(-1)<=(x/2)<=(1)']


~~~

## Bad.invariant
存在满足前提且使结论为假的输入

~~~text
['(-1)<=(2*x)<=(1)']
(-1)<=(2*x)<=(1)
{'x': '3/4'}
~~~

## Good.contraction
2 条结论的否定均不可满足

~~~text
['(x)!=0 or (-x/2)==0', '(x)==0 or abs((-x/2))<abs((x))']


~~~

## Bad.contraction
存在满足前提且使结论为假的输入

~~~text
['(x)!=0 or (-x)==0', '(x)==0 or abs((-x))<abs((x))']
(x)==0 or abs((-x))<abs((x))
{'x': '-1'}
~~~

## Good.injective
1 条结论的否定均不可满足

~~~text
['(a*v+b)!=(propAux0*v+propAux1) or (a*w+b)!=(propAux0*w+propAux1) or (a==propAux0 and b==propAux1)']


~~~

## Bad.injective
存在满足前提且使结论为假的输入

~~~text
['(a*v+b)!=(propAux0*v+propAux1) or (a*w+b)!=(propAux0*w+propAux1) or (a==propAux0 and b==propAux1)']
(a*v+b)!=(propAux0*v+propAux1) or (a*w+b)!=(propAux0*w+propAux1) or (a==propAux0 and b==propAux1)
{'a': '0', 'b': '0', 'v': '0', 'w': '0', 'propAux0': '-1', 'propAux1': '0'}
~~~

## Good.unit
1 条结论的否定均不可满足

~~~text
['((1-t*t)/(1+t*t))*((1-t*t)/(1+t*t))+(2*t/(1+t*t))*(2*t/(1+t*t))==1']


~~~

## Bad.unit
存在满足前提且使结论为假的输入

~~~text
['(1)*(1)+(0)*(0)+(1)*(1)==1']
(1)*(1)+(0)*(0)+(1)*(1)==1
{'t': '0'}
~~~

## Good.norm
1 条结论的否定均不可满足

~~~text
['(rx)*(rx)+(ry)*(ry)==(px)*(px)+(py)*(py)']


~~~

## Bad.norm
存在满足前提且使结论为假的输入

~~~text
['(rx)*(rx)+(ry+1)*(ry+1)==(px)*(px)+(py)*(py)']
(rx)*(rx)+(ry+1)*(ry+1)==(px)*(px)+(py)*(py)
{'c': '-1', 's': '0', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0'}
~~~

## Good.simplex
3 条结论的否定均不可满足

~~~text
['(p)>=0', '(1-p)>=0', '(p)+(1-p)==1']


~~~

## Bad.simplex
存在满足前提且使结论为假的输入

~~~text
['(p)>=0', '(p)>=0', '(p)+(p)==1']
(p)+(p)==1
{'p': '0'}
~~~

## Good.ess
5 条结论的否定均不可满足

~~~text
['(1/4)>=0', '(3/4)>=0', '(1/4)+(3/4)==1', '(8/5)*((1/4)*(1/4)+(3/4)*(3/4))==1', '1<=(8/5)<=2']


~~~

## Bad.ess
存在满足前提且使结论为假的输入

~~~text
['(1/4)>=0', '(3/4)>=0', '(1/4)+(3/4)==1', '(2)*((1/4)*(1/4)+(3/4)*(3/4))==1', '1<=(2)<=2']
(2)*((1/4)*(1/4)+(3/4)*(3/4))==1
{}
~~~

## Good.twist
2 条结论的否定均不可满足

~~~text
['(refX)==(vx)-(b)*(w)', '(refY)==(vy)+(a)*(w)']


~~~

## Bad.twist
存在满足前提且使结论为假的输入

~~~text
['(refX)==(vx)-(b)*(w)', '(vy-a*w)==(vy)+(a)*(w)']
(vy-a*w)==(vy)+(a)*(w)
{'vx': '0', 'vy': '0', 'a': '1', 'b': '0', 'w': '1', 'refX': '0', 'refY': '1'}
~~~

## Good.diff_drive
2 条结论的否定均不可满足

~~~text
['(track)>0', '2*(forward)==(left)+(right)', '(track)*(omega)==(right)-(left)']


~~~

## Bad.diff_drive
存在满足前提且使结论为假的输入

~~~text
['(track)>0', '2*(forward)==(right)+(left)', '(track)*(omega)==(left)-(right)']
(track)*(omega)==(left)-(right)
{'left': '1', 'right': '0', 'track': '1', 'forward': '1/2', 'omega': '-1'}
~~~

## Good.ackermann
1 条结论的否定均不可满足

~~~text
['(L)>0', '(L)*(omega)==(v)*(t)']


~~~

## Bad.ackermann
存在满足前提且使结论为假的输入

~~~text
['(L)>0', '(L)*(-omega)==(v)*(t)']
(L)*(-omega)==(v)*(t)
{'L': '1', 'v': '-1', 't': '-1', 'k': '-1', 'omega': '1'}
~~~

## Good.curvature
2 条结论的否定均不可满足

~~~text
['(2)>0', '(2)*abs((clip(w,-abs(v)/2,abs(v)/2)))<=abs((v))']


~~~

## Bad.curvature
存在满足前提且使结论为假的输入

~~~text
['(2)>0', '(2)*abs((w))<=abs((v))']
(2)*abs((w))<=abs((v))
{'v': '0', 'w': '-1'}
~~~

## Good.euler
4 条结论的否定均不可满足

~~~text
['(1)>0', '(c)**2+(s)**2==1', '(v*c-a*w*s)==((v)*(c)-(a)*(w)*(s))*(1)', '(v*s+a*w*c)==((v)*(s)+(a)*(w)*(c))*(1)', '(w)==(w)*(1)']


~~~

## Bad.euler
存在满足前提且使结论为假的输入

~~~text
['(1)>0', '(c)**2+(s)**2==1', '(v*c)==((v)*(c)-(a)*(w)*(s))*(1)', '(v*s)==((v)*(s)+(a)*(w)*(c))*(1)', '(w)==(w)*(1)']
(v*c)==((v)*(c)-(a)*(w)*(s))*(1)
{'c': '0', 's': '-1', 'px': '0', 'py': '0', 'rx': '0', 'ry': '0', 'v': '0', 'w': '1', 'a': '1'}
~~~

## Good.projection
2 条结论的否定均不可满足

~~~text
['(Z)>0', '(fx)>0', '(fy)>0', '((u)-(cx))*(Z)==(fx)*(X)', '((v)-(cy))*(Z)==(fy)*(Y)']


~~~

## Bad.projection
存在满足前提且使结论为假的输入

~~~text
['(Z)>0', '(fx)>0', '(fy)>0', '((v)-(cx))*(Z)==(fx)*(X)', '((u)-(cy))*(Z)==(fy)*(Y)']
((v)-(cx))*(Z)==(fx)*(X)
{'X': '-1', 'Y': '0', 'Z': '1', 'dist2': '2', 'fx': '1', 'fy': '1', 'cx': '0', 'cy': '0', 'u': '-1', 'v': '0', 'ux': '1', 'uy': '0', 'uz': '1', 'vx': '0', 'vy': '1', 'vz': '0'}
~~~

## Good.plane
1 条结论的否定均不可满足

~~~text
['(nx)**2+(ny)**2+(nz)**2==1', '(res)==(Px-qx)*(nx)+(Py-qy)*(ny)+(Pz-qz)*(nz)']


~~~

## Bad.plane
存在满足前提且使结论为假的输入

~~~text
['(nx)**2+(ny)**2+(nz)**2==1', '(-res)==(Px-qx)*(nx)+(Py-qy)*(ny)+(Pz-qz)*(nz)']
(-res)==(Px-qx)*(nx)+(Py-qy)*(ny)+(Pz-qz)*(nz)
{'X': '0', 'Y': '0', 'Z': '0', 'dist2': '0', 'dx': '0', 'dy': '-1', 'dz': '0', 'wx': '0', 'wy': '0', 'wz': '0', 'Px': '0', 'Py': '-1', 'Pz': '0', 'nx': '0', 'ny': '-1', 'nz': '0', 'qx': '0', 'qy': '0', 'qz': '0', 'res': '1'}
~~~

## Good.scale
2 条结论的否定均不可满足

~~~text
['((propAuxScale*X)/(propAuxScale*Z))==(X/Z)', '((propAuxScale*Y)/(propAuxScale*Z))==(Y/Z)']


~~~

## Bad.scale
存在满足前提且使结论为假的输入

~~~text
['((propAuxScale*X)/(propAuxScale*Z))==(X/Z)', '((propAuxScale*Y))==(Y)']
((propAuxScale*Y))==(Y)
{'X': '0', 'Y': '-1', 'Z': '1', 'propAuxScale': '1/2'}
~~~

## Good.gain
1 条结论的否定均不可满足

~~~text
['(P)>=0', '(R)>0', '(K)*((H)*(H)*(P)+(R))==(P)*(H)']


~~~

## Bad.gain
存在满足前提且使结论为假的输入

~~~text
['(P)>=0', '(R)>0', '(k)*((H)*(H)*(P)+(R))==(P)*(H)']
(k)*((H)*(H)*(P)+(R))==(P)*(H)
{'P': '0', 'R': '1', 'H': '0', 'k': '-1', 'S': '1', 'K': '0', 'loss': '1', 'opt': '0'}
~~~

## Good.schur
2 条结论的否定均不可满足

~~~text
['((d)*(1/d))==(1)', '(S)==((a)-(((b)*(1/d))*(b)))']


~~~

## Bad.schur
存在满足前提且使结论为假的输入

~~~text
['((d)*(1/d))==(1)', '(a)==((a)-(((b)*(1/d))*(b)))']
(a)==((a)-(((b)*(1/d))*(b)))
{'a': '0', 'b': '1', 'd': '-1', 'p': '0', 'q': '0', 'x': '0', 'y': '0', 'S': '1', 'rhs': '0', 'r1': '0', 'r2': '0', 'yBack': '0'}
~~~

## Good.stationary
1 条结论的否定均不可满足

~~~text
['(1)*(1)+(1)*(-1)==0']


~~~

## Bad.stationary
存在满足前提且使结论为假的输入

~~~text
['(1)*(1)+(1)*(1)==0']
(1)*(1)+(1)*(1)==0
{}
~~~

## Good.brake
1 条结论的否定均不可满足

~~~text
['(v)>=0', '(t)>=0', '(a)>0', '2*(a)*((v*t+v*v/(2*a))-(v)*(t))>=(v)**2']


~~~

## Bad.brake
存在满足前提且使结论为假的输入

~~~text
['(v)>=0', '(t)>=0', '(a)>0', '2*(a)*((v*v/(2*a))-(v)*(t))>=(v)**2']
2*(a)*((v*v/(2*a))-(v)*(t))>=(v)**2
{'v': '1', 't': '1', 'a': '1'}
~~~

## Good.distance
2 条结论的否定均不可满足

~~~text
['(5)>=0', '(5)**2==(3)*(3)+(4)*(4)']


~~~

## Bad.distance
存在满足前提且使结论为假的输入

~~~text
['(-5)>=0', '(-5)**2==(3)*(3)+(4)*(4)']
(-5)>=0
{}
~~~

## Good.equality
1 条结论的否定均不可满足

~~~text
['((p-q)**2)==(p*p-2*p*q+q*q)']


~~~

## Bad.equality
存在满足前提且使结论为假的输入

~~~text
['((p-q)**2)==(p*p+q*q)']
((p-q)**2)==(p*p+q*q)
{'p': '-1', 'q': '-1'}
~~~

## Good.lyapunov
3 条结论的否定均不可满足

~~~text
['(x*x)>=0', '(x*x)!=0 or ((x*x)==0 and (x*x/4)==0)', '(x*x)==0 or (0<=(x*x/4) and (x*x/4)<(x*x))']


~~~

## Bad.lyapunov
存在满足前提且使结论为假的输入

~~~text
['(x*x)>=0', '(x*x)!=0 or ((x*x)==0 and (x*x)==0)', '(x*x)==0 or (0<=(x*x) and (x*x)<(x*x))']
(x*x)==0 or (0<=(x*x) and (x*x)<(x*x))
{'x': '-1'}
~~~

## Good.chain
4 条结论的否定均不可满足

~~~text
['(1)==((0)*(2)+(1)*(1))', '(2)==((0)*(1)+(1)*(2))', '(-2)==((-1)*(2)+(0)*(1))', '(-1)==((-1)*(1)+(0)*(2))']


~~~

## Bad.chain
存在满足前提且使结论为假的输入

~~~text
['(-1)==((0)*(2)+(1)*(1))', '(2)==((0)*(1)+(1)*(2))', '(-2)==((-1)*(2)+(0)*(1))', '(1)==((-1)*(1)+(0)*(2))']
(-1)==((0)*(2)+(1)*(1))
{}
~~~

## Good.mse
1 条结论的否定均不可满足

~~~text
['(14/3)*3==(1)*(1)+(-2)*(-2)+(3)*(3)']


~~~

## Bad.mse
存在满足前提且使结论为假的输入

~~~text
['(14)*3==(1)*(1)+(-2)*(-2)+(3)*(3)']
(14)*3==(1)*(1)+(-2)*(-2)+(3)*(3)
{}
~~~

## Good.cross
3 条结论的否定均不可满足

~~~text
['(cx)==(a2)*(b3)-(a3)*(b2)', '(cy)==(a3)*(b1)-(a1)*(b3)', '(cz)==(a1)*(b2)-(a2)*(b1)']


~~~

## Bad.cross
存在满足前提且使结论为假的输入

~~~text
['(-cx)==(a2)*(b3)-(a3)*(b2)', '(cy)==(a3)*(b1)-(a1)*(b3)', '(cz)==(a1)*(b2)-(a2)*(b1)']
(-cx)==(a2)*(b3)-(a3)*(b2)
{'a1': '0', 'a2': '-1/2', 'a3': '0', 'b1': '0', 'b2': '1', 'b3': '1', 'cx': '-1/2', 'cy': '0', 'cz': '0', 'ab': '-1/2', 'aa': '1/4', 'bb': '2'}
~~~

## Good.coverage
1 条结论的否定均不可满足

~~~text
['(t<2) or (t>=2)']


~~~

## Bad.coverage
存在满足前提且使结论为假的输入

~~~text
['(t<2) or (t>2)']
(t<2) or (t>2)
{'t': '2'}
~~~

## Good.exclusion
1 条结论的否定均不可满足

~~~text
['not ((t>=2) and (t<2))']


~~~

## Bad.exclusion
存在满足前提且使结论为假的输入

~~~text
['not ((t>=2) and (t<=2))']
not ((t>=2) and (t<=2))
{'t': '2'}
~~~

## Good.partition
4 条结论的否定均不可满足

~~~text
['(x<0) or (x==0) or (x>0)', 'not ((x==0) and (x<0))', 'not ((x>0) and (x<0))', 'not ((x>0) and (x==0))']


~~~

## Bad.partition
存在满足前提且使结论为假的输入

~~~text
['(x<=0) or (x==0) or (x>0)', 'not ((x==0) and (x<=0))', 'not ((x>0) and (x<=0))', 'not ((x>0) and (x==0))']
not ((x==0) and (x<=0))
{'x': '0'}
~~~

## Good.implication
1 条结论的否定均不可满足

~~~text
['not (x>2) or (x>0)']


~~~

## Bad.implication
存在满足前提且使结论为假的输入

~~~text
['not (x>2) or (x>3)']
not (x>2) or (x>3)
{'x': '5/2'}
~~~

## Good.dwell
2 条结论的否定均不可满足

~~~text
['(0.4)>=0', '(0.5)-(0.1)>=(0.4)']


~~~

## Bad.dwell
存在满足前提且使结论为假的输入

~~~text
['(0.4)>=0', '(0.49)-(0.1)>=(0.4)']
(0.49)-(0.1)>=(0.4)
{}
~~~

## Good.freshness
2 条结论的否定均不可满足

~~~text
['(0.2)>=0', '0<=(1)-(0.8)<=(0.2)']


~~~

## Bad.freshness
存在满足前提且使结论为假的输入

~~~text
['(0.2)>=0', '0<=(1)-(1.1)<=(0.2)']
0<=(1)-(1.1)<=(0.2)
{}
~~~

## Good.periodic
4 条结论的否定均不可满足

~~~text
['(2)>0', '(0.1)>=0', '(0.01)>=0', '(2)+(0.1)+(0.01)<=(2.11)']


~~~

## Bad.periodic
存在满足前提且使结论为假的输入

~~~text
['(2)>0', '(0.1)>=0', '(0.01)>=0', '(2)+(0.1)+(0.01)<=(2)']
(2)+(0.1)+(0.01)<=(2)
{}
~~~

## Good.balance
5 条结论的否定均不可满足

~~~text
['(100)>=0', '(5)>=0', '(30)>=0', '(65)>=0', '(100)==(5)+(30)+(65)']


~~~

## Bad.balance
存在满足前提且使结论为假的输入

~~~text
['(100)>=0', '(6)>=0', '(30)>=0', '(65)>=0', '(100)==(6)+(30)+(65)']
(100)==(6)+(30)+(65)
{}
~~~

## Good.timeout
2 条结论的否定均不可满足

~~~text
['not (T>0 and t>=T) or ((T)>0 and (t)>=(T))', 'not ((T)>0 and (t)>=(T)) or (T>0 and t>=T)']


~~~

## Bad.timeout
存在满足前提且使结论为假的输入

~~~text
['not (t>=T) or ((T)>0 and (t)>=(T))', 'not ((T)>0 and (t)>=(T)) or (t>=T)']
not (t>=T) or ((T)>0 and (t)>=(T))
{'T': '0', 't': '0'}
~~~

## Good.ordered
2 条结论的否定均不可满足

~~~text
['(0)<=(1)', '(1)<=(2)']


~~~

## Bad.ordered
存在满足前提且使结论为假的输入

~~~text
['(0)<=(2)', '(2)<=(1)']
(2)<=(1)
{}
~~~
