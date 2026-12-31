# 数学推导验证报告

FAILED 4 · UNKNOWN 1 · VERIFIED 6

结果针对提交的形式化命题。通过项受上游假设约束。发布列保留最后一套有效版本。

| 编号 | 推导 | 本次版本 | 状态 | 发布 | 直接引用 |
|---|---|---:|---|---|---|
| AGV.control | 速度更新 | 3 | VERIFIED | 3 |  |
| AGV.estimate | 纵向误差观测 | 3 | VERIFIED | 3 |  |
| AGV.excited | 纵向误差观测 | 3 | VERIFIED | 3 |  |
| AGV.guard | 控制分支 | 3 | FAILED | — |  |
| AGV.rotation | 车体到地图 | 3 | VERIFIED | 3 |  |
| Filter.model | 线性预测 | 3 | VERIFIED | 3 |  |
| Filter.omission | 线性预测 | 3 | FAILED | — |  |
| Missing | 物理结论 | 3 | UNKNOWN | — |  |
| Series | 局部展开 | 3 | FAILED | — |  |
| SLAM.badSign | 地标平方距离残差 | 3 | FAILED | — |  |
| SLAM.range | 地标平方距离残差 | 3 | VERIFIED | 3 |  |

## AGV.control　速度更新

**VERIFIED**　3 项必检通过，另有 0 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 必检 | 离散变化率界 | 比较离散更新与标称双向变化率界，需核实加减速是否相同 | VERIFIED |
| L2 必检 | 值域上下界 | 从限幅表达式提取输出范围 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "AGV.control",
  "title": "速度更新",
  "derivation": [
    "w_next = clip(request, w-rate_max*dt, w+rate_max*dt)"
  ],
  "assume": [
    "dt > 0",
    "rate_max > 0"
  ],
  "proved": [],
  "assumptions": [
    "dt > 0",
    "rate_max > 0"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "bounded_rate",
      "title": "离散变化率界",
      "why": "比较离散更新与标称双向变化率界，需核实加减速是否相同",
      "required": true,
      "statement": "w_next = clip(request, w-rate_max*dt, w+rate_max*dt)",
      "claims": [
        "(dt)>0",
        "(rate_max)>=0",
        "abs((w_next)-(w))<=(rate_max)*(dt)"
      ],
      "status": "VERIFIED",
      "message": "2 条结论的否定均不可满足",
      "given": [
        "(dt)>0"
      ]
    },
    {
      "level": "L2",
      "kind": "range",
      "title": "值域上下界",
      "why": "从限幅表达式提取输出范围",
      "required": true,
      "statement": "w_next = clip(request, w-rate_max*dt, w+rate_max*dt)",
      "claims": [
        "((w)-((rate_max)*(dt)))<=(w_next)<=((w)+((rate_max)*(dt)))"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>


## AGV.estimate　纵向误差观测

**VERIFIED**　2 项必检通过，另有 4 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 不成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 参数到输出的雅可比是否处处满列秩 | 不成立 |
| L2 诊断 | 参数反演唯一性 | 同一观测能否由不同参数产生 | 不成立 |
| L2 必检 | 雅可比与梯度 | 对 h 按参数声明顺序逐分量求导并核对 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**诊断 · 对称矩阵**　存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=2

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=0

**诊断 · 满列秩与线性可辨识性**　存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=0

**诊断 · 参数反演唯一性**　相同输出下的两组参数　tau 为 0 和 -1，b 为 0 和 0。反例输入 tau=0, b=0, v1=0, v2=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "AGV.estimate",
  "title": "纵向误差观测",
  "derivation": [
    "h(tau,b) = [v1*tau+b, v2*tau+b]",
    "J = [[v1,1],[v2,1]]"
  ],
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "(v1)==(v1)",
        "(1)==(v2)",
        "(v2)==(1)",
        "(1)==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(1)==(v2)",
      "witness": {
        "tau": "0",
        "b": "0",
        "v1": "0",
        "v2": "2",
        "h_1": "0",
        "h_2": "0",
        "J_1_1": "0",
        "J_1_2": "1",
        "J_2_1": "2",
        "J_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=2"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "((v1)*(v1)+(v2)*(v2))==(1)",
        "((v1)*(1)+(v2)*(1))==(0)",
        "((1)*(v1)+(1)*(v2))==(0)",
        "((1)*(1)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((v1)*(v1)+(v2)*(v2))==(1)",
      "witness": {
        "tau": "0",
        "b": "0",
        "v1": "0",
        "v2": "0",
        "h_1": "0",
        "h_2": "0",
        "J_1_1": "0",
        "J_1_2": "1",
        "J_2_1": "0",
        "J_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=0"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "参数到输出的雅可比是否处处满列秩",
      "required": false,
      "statement": "h(tau,b) = [v1*tau+b, v2*tau+b]",
      "claims": [
        "((diff((((v1)*(tau))+(b)),tau))*(propAux0)+(diff((((v1)*(tau))+(b)),b))*(propAux1))!=0 or ((diff((((v2)*(tau))+(b)),tau))*(propAux0)+(diff((((v2)*(tau))+(b)),b))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((diff((((v1)*(tau))+(b)),tau))*(propAux0)+(diff((((v1)*(tau))+(b)),b))*(propAux1))!=0 or ((diff((((v2)*(tau))+(b)),tau))*(propAux0)+(diff((((v2)*(tau))+(b)),b))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0",
      "witness": {
        "tau": "0",
        "b": "0",
        "v1": "0",
        "v2": "0",
        "h_1": "0",
        "h_2": "0",
        "J_1_1": "0",
        "J_1_2": "1",
        "J_2_1": "0",
        "J_2_2": "1",
        "propAux0": "-1",
        "propAux1": "0"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 tau=0, b=0, v1=0, v2=0"
    },
    {
      "level": "L2",
      "kind": "injective",
      "title": "参数反演唯一性",
      "why": "同一观测能否由不同参数产生",
      "required": false,
      "statement": "h(tau,b) = [v1*tau+b, v2*tau+b]",
      "claims": [
        "(((v1)*(tau))+(b))!=(((v1)*(propAux0))+(propAux1)) or (((v2)*(tau))+(b))!=(((v2)*(propAux0))+(propAux1)) or (tau==propAux0 and b==propAux1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(((v1)*(tau))+(b))!=(((v1)*(propAux0))+(propAux1)) or (((v2)*(tau))+(b))!=(((v2)*(propAux0))+(propAux1)) or (tau==propAux0 and b==propAux1)",
      "witness": {
        "tau": "0",
        "b": "0",
        "v1": "0",
        "v2": "0",
        "propAux0": "-1",
        "propAux1": "0"
      },
      "reason": "counterexample",
      "detail": "相同输出下的两组参数　tau 为 0 和 -1，b 为 0 和 0。反例输入 tau=0, b=0, v1=0, v2=0"
    },
    {
      "level": "L2",
      "kind": "jacobian",
      "title": "雅可比与梯度",
      "why": "对 h 按参数声明顺序逐分量求导并核对",
      "required": true,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "(v1)==(diff((((v1)*(tau))+(b)),tau))",
        "(1)==(diff((((v1)*(tau))+(b)),b))",
        "(v2)==(diff((((v2)*(tau))+(b)),tau))",
        "(1)==(diff((((v2)*(tau))+(b)),b))"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>


## AGV.excited　纵向误差观测

**VERIFIED**　2 项必检通过，另有 4 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 不成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 参数到输出的雅可比是否处处满列秩 | 成立 |
| L2 诊断 | 参数反演唯一性 | 同一观测能否由不同参数产生 | 成立 |
| L2 必检 | 雅可比与梯度 | 对 h 按参数声明顺序逐分量求导并核对 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**诊断 · 对称矩阵**　存在满足前提且使结论为假的输入。反例输入 v1=3, v2=2, tau=0, b=0

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 v1=0, v2=-2, tau=0, b=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "AGV.excited",
  "title": "纵向误差观测",
  "derivation": [
    "h(tau,b) = [v1*tau+b, v2*tau+b]",
    "J = [[v1,1],[v2,1]]"
  ],
  "assume": [
    "v1 != v2"
  ],
  "proved": [],
  "assumptions": [
    "v1 != v2"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "(v1)==(v1)",
        "(1)==(v2)",
        "(v2)==(1)",
        "(1)==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(1)==(v2)",
      "witness": {
        "v1": "3",
        "v2": "2",
        "tau": "0",
        "b": "0",
        "h_1": "0",
        "h_2": "0",
        "J_1_1": "3",
        "J_1_2": "1",
        "J_2_1": "2",
        "J_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 v1=3, v2=2, tau=0, b=0"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "((v1)*(v1)+(v2)*(v2))==(1)",
        "((v1)*(1)+(v2)*(1))==(0)",
        "((1)*(v1)+(1)*(v2))==(0)",
        "((1)*(1)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((v1)*(v1)+(v2)*(v2))==(1)",
      "witness": {
        "v1": "0",
        "v2": "-2",
        "tau": "0",
        "b": "0",
        "h_1": "0",
        "h_2": "0",
        "J_1_1": "0",
        "J_1_2": "1",
        "J_2_1": "-2",
        "J_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 v1=0, v2=-2, tau=0, b=0"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "参数到输出的雅可比是否处处满列秩",
      "required": false,
      "statement": "h(tau,b) = [v1*tau+b, v2*tau+b]",
      "claims": [
        "((diff((((v1)*(tau))+(b)),tau))*(propAux0)+(diff((((v1)*(tau))+(b)),b))*(propAux1))!=0 or ((diff((((v2)*(tau))+(b)),tau))*(propAux0)+(diff((((v2)*(tau))+(b)),b))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "injective",
      "title": "参数反演唯一性",
      "why": "同一观测能否由不同参数产生",
      "required": false,
      "statement": "h(tau,b) = [v1*tau+b, v2*tau+b]",
      "claims": [
        "(((v1)*(tau))+(b))!=(((v1)*(propAux0))+(propAux1)) or (((v2)*(tau))+(b))!=(((v2)*(propAux0))+(propAux1)) or (tau==propAux0 and b==propAux1)"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "jacobian",
      "title": "雅可比与梯度",
      "why": "对 h 按参数声明顺序逐分量求导并核对",
      "required": true,
      "statement": "J = [[v1,1],[v2,1]]",
      "claims": [
        "(v1)==(diff((((v1)*(tau))+(b)),tau))",
        "(1)==(diff((((v1)*(tau))+(b)),b))",
        "(v2)==(diff((((v2)*(tau))+(b)),tau))",
        "(1)==(diff((((v2)*(tau))+(b)),b))"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>


## AGV.guard　控制分支

**FAILED**　存在满足前提且使结论为假的输入

**反例或证据**

~~~json
{
  "v": "0"
}
~~~

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 必检 | 守卫完备性 | 同一输入是否至少触发一个分支 | VERIFIED |
| L2 必检 | 守卫互斥性 | 同一输入是否可能触发多个分支 | FAILED |
| L2 必检 | 守卫互斥且完备 | 分支整体是否形成互斥且完备的划分 | FAILED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**必检 · 守卫互斥性**　存在满足前提且使结论为假的输入

~~~text
guard_hold、guard_drive
{'v': '0'}
~~~

**必检 · 守卫互斥且完备**　存在满足前提且使结论为假的输入

~~~text
guard_hold、guard_drive
{'v': '0'}
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "AGV.guard",
  "title": "控制分支",
  "derivation": [
    "guard_hold = v <= 0",
    "guard_drive = v >= 0"
  ],
  "claim": "not ((v >= 0) and (v <= 0))",
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "coverage",
      "title": "守卫完备性",
      "why": "同一输入是否至少触发一个分支",
      "required": true,
      "statement": "guard_hold、guard_drive",
      "claims": [
        "(v <= 0) or (v >= 0)"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "exclusion",
      "title": "守卫互斥性",
      "why": "同一输入是否可能触发多个分支",
      "required": true,
      "statement": "guard_hold、guard_drive",
      "claims": [
        "not ((v >= 0) and (v <= 0))"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "not ((v >= 0) and (v <= 0))",
      "witness": {
        "v": "0"
      },
      "reason": "counterexample"
    },
    {
      "level": "L2",
      "kind": "partition",
      "title": "守卫互斥且完备",
      "why": "分支整体是否形成互斥且完备的划分",
      "required": true,
      "statement": "guard_hold、guard_drive",
      "claims": [
        "(v <= 0) or (v >= 0)",
        "not ((v >= 0) and (v <= 0))"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "not ((v >= 0) and (v <= 0))",
      "witness": {
        "v": "0"
      },
      "reason": "counterexample"
    }
  ]
}
~~~

</details>


## AGV.rotation　车体到地图

**VERIFIED**　2 项必检通过，另有 2 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 不成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 成立 |
| L2 必检 | 旋转矩阵 SO(2)/SO(3) | 旋转矩阵应正交且行列式为 +1 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**诊断 · 对称矩阵**　存在满足前提且使结论为假的输入。反例输入 cosOf_theta=0, sinOf_theta=-1

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "AGV.rotation",
  "title": "车体到地图",
  "derivation": [
    "R = [[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]"
  ],
  "proved": [],
  "assumptions": [
    "cosOf_theta*cosOf_theta+sinOf_theta*sinOf_theta==1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "R = [[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]",
      "claims": [
        "(cosOf_theta)==(cosOf_theta)",
        "(-(sinOf_theta))==(sinOf_theta)",
        "(sinOf_theta)==(-(sinOf_theta))",
        "(cosOf_theta)==(cosOf_theta)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(-(sinOf_theta))==(sinOf_theta)",
      "witness": {
        "cosOf_theta": "0",
        "sinOf_theta": "-1",
        "R_1_1": "0",
        "R_1_2": "1",
        "R_2_1": "-1",
        "R_2_2": "0"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 cosOf_theta=0, sinOf_theta=-1"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "R = [[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]",
      "claims": [
        "((cosOf_theta)*(cosOf_theta)+(sinOf_theta)*(sinOf_theta))==(1)",
        "((cosOf_theta)*(-(sinOf_theta))+(sinOf_theta)*(cosOf_theta))==(0)",
        "((-(sinOf_theta))*(cosOf_theta)+(cosOf_theta)*(sinOf_theta))==(0)",
        "((-(sinOf_theta))*(-(sinOf_theta))+(cosOf_theta)*(cosOf_theta))==(1)"
      ],
      "status": "VERIFIED",
      "message": "3 条结论的否定均不可满足",
      "given": [
        "((cosOf_theta)*(cosOf_theta)+(sinOf_theta)*(sinOf_theta))==(1)"
      ]
    },
    {
      "level": "L2",
      "kind": "rotation",
      "title": "旋转矩阵 SO(2)/SO(3)",
      "why": "旋转矩阵应正交且行列式为 +1",
      "required": true,
      "statement": "R = [[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]",
      "claims": [
        "((cosOf_theta)*(cosOf_theta)+(sinOf_theta)*(sinOf_theta))==(1)",
        "((cosOf_theta)*(-(sinOf_theta))+(sinOf_theta)*(cosOf_theta))==(0)",
        "((-(sinOf_theta))*(cosOf_theta)+(cosOf_theta)*(sinOf_theta))==(0)",
        "((-(sinOf_theta))*(-(sinOf_theta))+(cosOf_theta)*(cosOf_theta))==(1)",
        "(1)*(cosOf_theta)*(cosOf_theta)+(-1)*(-(sinOf_theta))*(sinOf_theta)==1"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足",
      "given": [
        "((cosOf_theta)*(cosOf_theta)+(sinOf_theta)*(sinOf_theta))==(1)"
      ]
    }
  ]
}
~~~

</details>


## Filter.model　线性预测

**VERIFIED**　5 项必检通过，另有 15 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 不成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 线性协方差传播 FPFᵀ+Q | 线性预测的协方差传播，假设过程噪声不相关 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=0

**诊断 · 对称矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=1

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=1

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "Filter.model",
  "title": "线性预测",
  "derivation": [
    "P = [[2,0],[0,1]]",
    "F = [[1,dt],[0,1]]",
    "Q = [[1,0],[0,1]]",
    "P_next = F @ P @ F.T + Q"
  ],
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "((2)*(2)+(0)*(0))==(1)",
        "((2)*(0)+(0)*(1))==(0)",
        "((0)*(2)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((2)*(2)+(0)*(0))==(1)",
      "witness": {
        "dt": "0",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "0",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "3",
        "P_next_1_2": "0",
        "P_next_2_1": "0",
        "P_next_2_2": "2"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=0"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(dt)==(0)",
        "(0)==(dt)",
        "(1)==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(dt)==(0)",
      "witness": {
        "dt": "1",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "1",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "4",
        "P_next_1_2": "1",
        "P_next_2_1": "1",
        "P_next_2_2": "2"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=1"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(dt)+(0)*(1))==(0)",
        "((dt)*(1)+(1)*(0))==(0)",
        "((dt)*(dt)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((1)*(dt)+(0)*(1))==(0)",
      "witness": {
        "dt": "1",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "1",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "4",
        "P_next_1_2": "1",
        "P_next_2_1": "1",
        "P_next_2_2": "2"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=1"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(0)+(0)*(1))==(0)",
        "((0)*(1)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1)))==(1)",
        "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2)))==(0)",
        "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1)))==(0)",
        "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2)))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1)))==(1)",
      "witness": {
        "dt": "0",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "0",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "3",
        "P_next_1_2": "0",
        "P_next_2_1": "0",
        "P_next_2_2": "2"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=0"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*((2)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((2)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "((2)*(propAux0)+(0)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "((1)*(propAux0)+(dt)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*((1)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((1)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "((1)*(propAux0)+(0)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))",
        "((propAux0)*(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*(propAux0)+((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))*(propAux1))+(propAux1)*(((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*(propAux0)+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*(propAux0)+((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))*(propAux1))+(propAux1)*(((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*(propAux0)+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "(((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))*(propAux0)+((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))*(propAux1))!=0 or (((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))*(propAux0)+((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "covariance",
      "title": "线性协方差传播 FPFᵀ+Q",
      "why": "线性预测的协方差传播，假设过程噪声不相关",
      "required": true,
      "statement": "P_next = F @ P @ F.T + Q",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))",
        "((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>


## Filter.omission　线性预测

**FAILED**　存在满足前提且使结论为假的输入

**反例或证据**

~~~json
{
  "dt": "0",
  "P_1_1": "2",
  "P_1_2": "0",
  "P_2_1": "0",
  "P_2_2": "1",
  "F_1_1": "1",
  "F_1_2": "0",
  "F_2_1": "0",
  "F_2_2": "1",
  "Q_1_1": "1",
  "Q_1_2": "0",
  "Q_2_1": "0",
  "Q_2_2": "1",
  "P_next_1_1": "2",
  "P_next_1_2": "0",
  "P_next_2_1": "0",
  "P_next_2_2": "1"
}
~~~

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 不成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 成立 |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 不成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 半正定 | 协方差矩阵应对称、半正定 | VERIFIED |
| L2 诊断 | 严格正定 | 协方差是否额外满足严格正定 | 成立 |
| L2 诊断 | 满列秩与线性可辨识性 | 方阵是否可逆 | 成立 |
| L2 必检 | 线性协方差传播 FPFᵀ+Q | 线性预测的协方差传播，假设过程噪声不相关 | FAILED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**必检 · 线性协方差传播 FPFᵀ+Q**　等式左边为 2，右边为 3

~~~text
P_next = F @ P @ F.T
{'dt': '0', 'P_1_1': '2', 'P_1_2': '0', 'P_2_1': '0', 'P_2_2': '1', 'F_1_1': '1', 'F_1_2': '0', 'F_2_1': '0', 'F_2_2': '1', 'Q_1_1': '1', 'Q_1_2': '0', 'Q_2_1': '0', 'Q_2_2': '1', 'P_next_1_1': '2', 'P_next_1_2': '0', 'P_next_2_1': '0', 'P_next_2_2': '1'}
~~~

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=0

**诊断 · 对称矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=1

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=1

**诊断 · 正交矩阵**　存在满足前提且使结论为假的输入。反例输入 dt=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "Filter.omission",
  "title": "线性预测",
  "derivation": [
    "P = [[2,0],[0,1]]",
    "F = [[1,dt],[0,1]]",
    "Q = [[1,0],[0,1]]",
    "P_next = F @ P @ F.T"
  ],
  "claim": "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "((2)*(2)+(0)*(0))==(1)",
        "((2)*(0)+(0)*(1))==(0)",
        "((0)*(2)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((2)*(2)+(0)*(0))==(1)",
      "witness": {
        "dt": "0",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "0",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "2",
        "P_next_1_2": "0",
        "P_next_2_1": "0",
        "P_next_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=0"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(dt)==(0)",
        "(0)==(dt)",
        "(1)==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(dt)==(0)",
      "witness": {
        "dt": "1",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "1",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "3",
        "P_next_1_2": "1",
        "P_next_2_1": "1",
        "P_next_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=1"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(dt)+(0)*(1))==(0)",
        "((dt)*(1)+(1)*(0))==(0)",
        "((dt)*(dt)+(1)*(1))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((1)*(dt)+(0)*(1))==(0)",
      "witness": {
        "dt": "1",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "1",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "3",
        "P_next_1_2": "1",
        "P_next_2_1": "1",
        "P_next_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=1"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(0)+(0)*(1))==(0)",
        "((0)*(1)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))",
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2)))==(1)",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2)))==(0)",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))*(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))*(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2)))==(0)",
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))*(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))*(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2)))==(1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2)))==(1)",
      "witness": {
        "dt": "0",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "0",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "2",
        "P_next_1_2": "0",
        "P_next_2_1": "0",
        "P_next_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 dt=0"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*((2)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "(2)==(2)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((2)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "P = [[2,0],[0,1]]",
      "claims": [
        "((2)*(propAux0)+(0)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "F = [[1,dt],[0,1]]",
      "claims": [
        "((1)*(propAux0)+(dt)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*((1)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((1)*(propAux0)+(0)*(propAux1))+(propAux1)*((0)*(propAux0)+(1)*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "Q = [[1,0],[0,1]]",
      "claims": [
        "((1)*(propAux0)+(0)*(propAux1))!=0 or ((0)*(propAux0)+(1)*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "psd",
      "title": "半正定",
      "why": "协方差矩阵应对称、半正定",
      "required": true,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))",
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))",
        "((propAux0)*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))*(propAux1))+(propAux1)*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "pd",
      "title": "严格正定",
      "why": "协方差是否额外满足严格正定",
      "required": false,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))",
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))==(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))==(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))",
        "((propAux0)*(propAux0)+(propAux1)*(propAux1))==0 or ((propAux0)*((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))*(propAux1))+(propAux1)*((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))*(propAux1)))>0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "方阵是否可逆",
      "required": false,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))*(propAux1))!=0 or ((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))*(propAux0)+(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "VERIFIED",
      "message": "1 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "covariance",
      "title": "线性协方差传播 FPFᵀ+Q",
      "why": "线性预测的协方差传播，假设过程噪声不相关",
      "required": true,
      "statement": "P_next = F @ P @ F.T",
      "claims": [
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
        "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_2_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_2_2))+(Q_1_2))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_1_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_1_2))+(Q_2_1))",
        "(((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))==((((F_2_1)*(P_1_1)+(F_2_2)*(P_2_1))*(F_2_1)+((F_2_1)*(P_1_2)+(F_2_2)*(P_2_2))*(F_2_2))+(Q_2_2))"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))==((((F_1_1)*(P_1_1)+(F_1_2)*(P_2_1))*(F_1_1)+((F_1_1)*(P_1_2)+(F_1_2)*(P_2_2))*(F_1_2))+(Q_1_1))",
      "witness": {
        "dt": "0",
        "P_1_1": "2",
        "P_1_2": "0",
        "P_2_1": "0",
        "P_2_2": "1",
        "F_1_1": "1",
        "F_1_2": "0",
        "F_2_1": "0",
        "F_2_2": "1",
        "Q_1_1": "1",
        "Q_1_2": "0",
        "Q_2_1": "0",
        "Q_2_2": "1",
        "P_next_1_1": "2",
        "P_next_1_2": "0",
        "P_next_2_1": "0",
        "P_next_2_2": "1"
      },
      "reason": "counterexample",
      "detail": "等式左边为 2，右边为 3"
    }
  ]
}
~~~

</details>


## Missing　物理结论

**UNKNOWN**　存在无法解释的推导，未发布

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 对称矩阵 | 方阵与转置是否一致 | 成立 |
| L2 诊断 | 正交矩阵 | 方阵列向量是否构成标准正交组 | 成立 |
| L2 必检 | 旋转矩阵 SO(2)/SO(3) | 旋转矩阵应正交且行列式为 +1 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

未能解释　缺少可检验关系

~~~text
因此，车辆不会发生侧滑。
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "Missing",
  "title": "物理结论",
  "derivation": [
    "R = [[1,0],[0,1]]",
    "因此，车辆不会发生侧滑。"
  ],
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "symmetric",
      "title": "对称矩阵",
      "why": "方阵与转置是否一致",
      "required": false,
      "statement": "R = [[1,0],[0,1]]",
      "claims": [
        "(1)==(1)",
        "(0)==(0)",
        "(0)==(0)",
        "(1)==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "orthogonal",
      "title": "正交矩阵",
      "why": "方阵列向量是否构成标准正交组",
      "required": false,
      "statement": "R = [[1,0],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(0)+(0)*(1))==(0)",
        "((0)*(1)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)"
      ],
      "status": "VERIFIED",
      "message": "4 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "rotation",
      "title": "旋转矩阵 SO(2)/SO(3)",
      "why": "旋转矩阵应正交且行列式为 +1",
      "required": true,
      "statement": "R = [[1,0],[0,1]]",
      "claims": [
        "((1)*(1)+(0)*(0))==(1)",
        "((1)*(0)+(0)*(1))==(0)",
        "((0)*(1)+(1)*(0))==(0)",
        "((0)*(0)+(1)*(1))==(1)",
        "(1)*(1)*(1)+(-1)*(0)*(0)==1"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>


## Series　局部展开

**FAILED**　存在满足前提且使结论为假的输入

**反例或证据**

~~~json
{
  "x": "0"
}
~~~

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 必检 | 指定点的余项阶数 | 从大 O 余项提取阶数，逐项检查零点导数 | FAILED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**必检 · 指定点的余项阶数**　存在满足前提且使结论为假的输入

~~~text
1/(1+x) = 1-x+x^2 + O(x^4)
{'x': '0'}
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "Series",
  "title": "局部展开",
  "derivation": [
    "1/(1+x) = 1-x+x^2 + O(x^4)"
  ],
  "assume": [
    "x > -1"
  ],
  "claim": "(diff((diff((diff((((1)/((1)+(x)))-(((1)-(x))+((x)**(2)))),x)),x)),x))==0",
  "proved": [],
  "assumptions": [
    "x > -1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "taylor",
      "title": "指定点的余项阶数",
      "why": "从大 O 余项提取阶数，逐项检查零点导数",
      "required": true,
      "statement": "1/(1+x) = 1-x+x^2 + O(x^4)",
      "claims": [
        "(((1)/((1)+(x)))-(((1)-(x))+((x)**(2))))==0",
        "(diff((((1)/((1)+(x)))-(((1)-(x))+((x)**(2)))),x))==0",
        "(diff((diff((((1)/((1)+(x)))-(((1)-(x))+((x)**(2)))),x)),x))==0",
        "(diff((diff((diff((((1)/((1)+(x)))-(((1)-(x))+((x)**(2)))),x)),x)),x))==0"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(diff((diff((diff((((1)/((1)+(x)))-(((1)-(x))+((x)**(2)))),x)),x)),x))==0",
      "witness": {
        "x": "0"
      },
      "reason": "counterexample"
    }
  ]
}
~~~

</details>


## SLAM.badSign　地标平方距离残差

**FAILED**　存在满足前提且使结论为假的输入

**反例或证据**

~~~json
{
  "x": "0",
  "y": "-1/4",
  "mx": "0",
  "my": "0",
  "d": "0",
  "r": "1/16",
  "J_1_1": "0",
  "J_1_2": "1/2"
}
~~~

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 满列秩与线性可辨识性 | 参数到输出的雅可比是否处处满列秩 | 不成立 |
| L2 诊断 | 参数反演唯一性 | 同一观测能否由不同参数产生 | 不成立 |
| L2 诊断 | 海森矩阵半正定 | 目标函数的海森矩阵是否半正定 | 成立 |
| L2 必检 | 雅可比与梯度 | 对 r 按参数声明顺序逐分量求导并核对 | FAILED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**必检 · 雅可比与梯度**　提交分量为 1/2，独立求导为 -1/2

~~~text
J = [[2*(x-mx), -2*(y-my)]]
{'x': '0', 'y': '-1/4', 'mx': '0', 'my': '0', 'd': '0', 'r': '1/16', 'J_1_1': '0', 'J_1_2': '1/2'}
~~~

**诊断 · 满列秩与线性可辨识性**　存在满足前提且使结论为假的输入。反例输入 x=0, y=0, mx=0, my=0, d=0

**诊断 · 参数反演唯一性**　相同输出下的两组参数　x 为 0 和 0，y 为 0 和 -1。反例输入 x=0, y=0, mx=0, my=-1/2, d=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "SLAM.badSign",
  "title": "地标平方距离残差",
  "derivation": [
    "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
    "J = [[2*(x-mx), -2*(y-my)]]"
  ],
  "vars": [
    "x",
    "y",
    "mx",
    "my",
    "d"
  ],
  "assume": [
    "d >= 0"
  ],
  "claim": "((-(2))*((y)-(my)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))",
  "proved": [],
  "assumptions": [
    "d >= 0"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "参数到输出的雅可比是否处处满列秩",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "((diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))*(propAux0)+(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))*(propAux0)+(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0",
      "witness": {
        "x": "0",
        "y": "0",
        "mx": "0",
        "my": "0",
        "d": "0",
        "r": "0",
        "J_1_1": "0",
        "J_1_2": "0",
        "propAux0": "0",
        "propAux1": "-1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 x=0, y=0, mx=0, my=0, d=0"
    },
    {
      "level": "L2",
      "kind": "injective",
      "title": "参数反演唯一性",
      "why": "同一观测能否由不同参数产生",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "(((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2)))!=(((((propAux0)-(mx))**(2))+(((propAux1)-(my))**(2)))-((d)**(2))) or (x==propAux0 and y==propAux1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2)))!=(((((propAux0)-(mx))**(2))+(((propAux1)-(my))**(2)))-((d)**(2))) or (x==propAux0 and y==propAux1)",
      "witness": {
        "x": "0",
        "y": "0",
        "mx": "0",
        "my": "-1/2",
        "d": "0",
        "propAux0": "0",
        "propAux1": "-1"
      },
      "reason": "counterexample",
      "detail": "相同输出下的两组参数　x 为 0 和 0，y 为 0 和 -1。反例输入 x=0, y=0, mx=0, my=-1/2, d=0"
    },
    {
      "level": "L2",
      "kind": "convex",
      "title": "海森矩阵半正定",
      "why": "目标函数的海森矩阵是否半正定",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))",
        "((propAux0)*((diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))*(propAux0)+(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))*(propAux1))+(propAux1)*((diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))*(propAux0)+(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "jacobian",
      "title": "雅可比与梯度",
      "why": "对 r 按参数声明顺序逐分量求导并核对",
      "required": true,
      "statement": "J = [[2*(x-mx), -2*(y-my)]]",
      "claims": [
        "((2)*((x)-(mx)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))",
        "((-(2))*((y)-(my)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((-(2))*((y)-(my)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))",
      "witness": {
        "x": "0",
        "y": "-1/4",
        "mx": "0",
        "my": "0",
        "d": "0",
        "r": "1/16",
        "J_1_1": "0",
        "J_1_2": "1/2"
      },
      "reason": "counterexample",
      "detail": "提交分量为 1/2，独立求导为 -1/2"
    }
  ]
}
~~~

</details>


## SLAM.range　地标平方距离残差

**VERIFIED**　2 项必检通过，另有 3 项诊断

| 层级 | 类型 | 触发原因 | 结果 |
|---|---|---|---|
| L1 必检 | 实数定义域 | 检查输入域和定义是否合法 | VERIFIED |
| L2 诊断 | 满列秩与线性可辨识性 | 参数到输出的雅可比是否处处满列秩 | 不成立 |
| L2 诊断 | 参数反演唯一性 | 同一观测能否由不同参数产生 | 不成立 |
| L2 诊断 | 海森矩阵半正定 | 目标函数的海森矩阵是否半正定 | 成立 |
| L2 必检 | 雅可比与梯度 | 对 r 按参数声明顺序逐分量求导并核对 | VERIFIED |

诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。

**诊断 · 满列秩与线性可辨识性**　存在满足前提且使结论为假的输入。反例输入 x=0, y=0, mx=0, my=0, d=0

**诊断 · 参数反演唯一性**　相同输出下的两组参数　x 为 0 和 0，y 为 0 和 -1。反例输入 x=0, y=0, mx=0, my=-1/2, d=0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "id": "SLAM.range",
  "title": "地标平方距离残差",
  "derivation": [
    "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
    "J = [[2*(x-mx), 2*(y-my)]]"
  ],
  "vars": [
    "x",
    "y",
    "mx",
    "my",
    "d"
  ],
  "assume": [
    "d >= 0"
  ],
  "proved": [],
  "assumptions": [
    "d >= 0"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "domain",
      "title": "实数定义域",
      "why": "检查输入域和定义是否合法",
      "required": true,
      "statement": "前提和定义",
      "claims": [],
      "status": "VERIFIED",
      "message": "在给定前提下有可行输入，定义的分母和限幅区间有效"
    },
    {
      "level": "L2",
      "kind": "full_rank",
      "title": "满列秩与线性可辨识性",
      "why": "参数到输出的雅可比是否处处满列秩",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "((diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))*(propAux0)+(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "((diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))*(propAux0)+(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))*(propAux1))!=0 or ((propAux0)*(propAux0)+(propAux1)*(propAux1))==0",
      "witness": {
        "x": "0",
        "y": "0",
        "mx": "0",
        "my": "0",
        "d": "0",
        "r": "0",
        "J_1_1": "0",
        "J_1_2": "0",
        "propAux0": "0",
        "propAux1": "-1"
      },
      "reason": "counterexample",
      "detail": "存在满足前提且使结论为假的输入。反例输入 x=0, y=0, mx=0, my=0, d=0"
    },
    {
      "level": "L2",
      "kind": "injective",
      "title": "参数反演唯一性",
      "why": "同一观测能否由不同参数产生",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "(((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2)))!=(((((propAux0)-(mx))**(2))+(((propAux1)-(my))**(2)))-((d)**(2))) or (x==propAux0 and y==propAux1)"
      ],
      "status": "FAILED",
      "message": "存在满足前提且使结论为假的输入",
      "claim": "(((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2)))!=(((((propAux0)-(mx))**(2))+(((propAux1)-(my))**(2)))-((d)**(2))) or (x==propAux0 and y==propAux1)",
      "witness": {
        "x": "0",
        "y": "0",
        "mx": "0",
        "my": "-1/2",
        "d": "0",
        "propAux0": "0",
        "propAux1": "-1"
      },
      "reason": "counterexample",
      "detail": "相同输出下的两组参数　x 为 0 和 0，y 为 0 和 -1。反例输入 x=0, y=0, mx=0, my=-1/2, d=0"
    },
    {
      "level": "L2",
      "kind": "convex",
      "title": "海森矩阵半正定",
      "why": "目标函数的海森矩阵是否半正定",
      "required": false,
      "statement": "r(x,y) = (x-mx)^2 + (y-my)^2 - d^2",
      "claims": [
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))",
        "(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))==(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))",
        "((propAux0)*((diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),x))*(propAux0)+(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x),y))*(propAux1))+(propAux1)*((diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),x))*(propAux0)+(diff(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y),y))*(propAux1)))>=0"
      ],
      "status": "VERIFIED",
      "message": "5 条结论的否定均不可满足"
    },
    {
      "level": "L2",
      "kind": "jacobian",
      "title": "雅可比与梯度",
      "why": "对 r 按参数声明顺序逐分量求导并核对",
      "required": true,
      "statement": "J = [[2*(x-mx), 2*(y-my)]]",
      "claims": [
        "((2)*((x)-(mx)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),x))",
        "((2)*((y)-(my)))==(diff((((((x)-(mx))**(2))+(((y)-(my))**(2)))-((d)**(2))),y))"
      ],
      "status": "VERIFIED",
      "message": "2 条结论的否定均不可满足"
    }
  ]
}
~~~

</details>
