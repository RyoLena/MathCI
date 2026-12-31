# 数学推导验证报告

FAILED 3 · UNKNOWN 3 · VERIFIED 16

结果针对提交的形式化命题。通过项受上游假设约束。发布列保留最后一套有效版本。

| 编号 | 推导 | 本次版本 | 状态 | 发布 | 直接引用 |
|---|---|---:|---|---|---|
| A.all | 十条全被曲率门禁淘汰，回退引发左舵 | 2 | UNKNOWN | — |  |
| A.angle | 初始斜率及剩余横移量 | 2 | VERIFIED | 2 |  |
| A.at220 | 前缘距 2.20 m 时该候选已经超限 | 2 | VERIFIED | 2 |  |
| A.boundary | 五次插值的六个边界条件及几何曲率 | 2 | VERIFIED | 2 |  |
| A.distance | 同一静止障碍、同一纵向坐标的距离账 | 2 | FAILED | — |  |
| A.gate | 示例曲线在整个区间都不超过门限吗 | 2 | FAILED | — |  |
| A.lock | 小于 2 m 就一定取到下限吗 | 2 | FAILED | — |  |
| A.peak085 | 长度 0.85 m 的全段峰值界 | 2 | VERIFIED | 2 |  |
| A.peak100 | 长度 1 m 的全段峰值界 | 2 | VERIFIED | 2 |  |
| A.peak105 | 长度 1.05 m 的全段峰值界 | 2 | VERIFIED | 2 |  |
| A.peak165 | 长度 1.65 m 的全段峰值界 | 2 | VERIFIED | 2 |  |
| A.peak295 | 长度 2.95 m 的全段峰值界 | 2 | VERIFIED | 2 |  |
| A.ramp | 过渡段下限的精确触发条件 | 2 | VERIFIED | 2 |  |
| A.robust | 给定短过渡区间的超限见证 | 2 | VERIFIED | 2 |  |
| A.small | 同样的起始姿态和长度，小横移不一定被淘汰 | 2 | VERIFIED | 2 |  |
| A.standard | 零端点斜率五次基函数的二阶导峰值 | 2 | VERIFIED | 2 |  |
| A.terminal | 只使用终点平行条件得到的横移必要界的数值 | 2 | VERIFIED | 2 |  |
| B.bare | 改用裸车半宽的净空上界 | 2 | VERIFIED | 2 |  |
| B.cause | 靶点前移是这次向障碍侧反拉的原因 | 2 | UNKNOWN | — |  |
| B.clearance | 同中心同障碍的圆与外包矩形距离界 | 2 | VERIFIED | 2 |  |
| C.cause | 角减速上限放宽导致直线摇摆 | 2 | UNKNOWN | — |  |
| C.rates | 时延位移、角速度减幅和理想回零时间 | 2 | VERIFIED | 2 |  |

## A.all　十条全被曲率门禁淘汰，回退引发左舵

**UNKNOWN**　待形式化 unresolved("缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出")
~~~

待形式化 unresolved("缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.all",
  "title": "十条全被曲率门禁淘汰，回退引发左舵",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "unresolved(\"缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出\")"
  ],
  "note": "",
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "input",
      "title": "输入",
      "why": "第 1 步",
      "required": true,
      "statement": "unresolved(\"缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出\")"
    }
  ]
}
~~~

</details>


## A.angle　初始斜率及剩余横移量

**VERIFIED**　4 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
atan(-0.212556562)<-12*pi()/180
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
-12*pi()/180<atan(-0.212556561)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
-0.65-(-0.05)=-0.60
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
approx(5.774*0.60,3.46,0.005)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.angle",
  "title": "初始斜率及剩余横移量",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "atan(-0.212556562)<-12*pi()/180",
    "-12*pi()/180<atan(-0.212556561)",
    "-0.65-(-0.05)=-0.60",
    "approx(5.774*0.60,3.46,0.005)"
  ],
  "note": "",
  "proved": [
    "atan(-0.212556562)<-12*pi()/180",
    "-12*pi()/180<atan(-0.212556561)",
    "-0.65-(-0.05)=-0.60",
    "approx(5.774*0.60,3.46,0.005)"
  ],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "atan(-0.212556562)<-12*pi()/180",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "-12*pi()/180<atan(-0.212556561)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "-0.65-(-0.05)=-0.60",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "approx(5.774*0.60,3.46,0.005)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.at220　前缘距 2.20 m 时该候选已经超限

**VERIFIED**　2 步及相关运算条件全部通过

由长度公式可知不论 req_ramp 取值，L 都在该区间内。仅约束题述同一横移与初始斜率。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2>0.89^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
K2>0.52^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.at220",
  "title": "前缘距 2.20 m 时该候选已经超限",
  "vars": [
    "u",
    "L",
    "m"
  ],
  "assume": [
    "u=0.85",
    "0.85<=L<=1.65",
    "-0.213<=m<=-0.21"
  ],
  "let": {
    "D": "-0.60",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2>0.89^2",
    "K2>0.52^2"
  ],
  "note": "由长度公式可知不论 req_ramp 取值，L 都在该区间内。仅约束题述同一横移与初始斜率。",
  "proved": [
    "K2>0.89^2",
    "K2>0.52^2"
  ],
  "assumptions": [
    "u=0.85",
    "0.85<=L<=1.65",
    "-0.213<=m<=-0.21"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2>0.89^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "K2>0.52^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.boundary　五次插值的六个边界条件及几何曲率

**VERIFIED**　3 步及相关运算条件全部通过

假设局部参考线笔直，横移终点斜率和首尾二阶导为零，u=s/L。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
implies(u=0,y=0 and p=m and q=0)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=1,y=D and p=0 and q=0)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
K2<=q^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.boundary",
  "title": "五次插值的六个边界条件及几何曲率",
  "vars": [
    "u",
    "L",
    "D",
    "m"
  ],
  "assume": [
    "L>0",
    "0<=u<=1"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "implies(u=0,y=0 and p=m and q=0)",
    "implies(u=1,y=D and p=0 and q=0)",
    "K2<=q^2"
  ],
  "note": "假设局部参考线笔直，横移终点斜率和首尾二阶导为零，u=s/L。",
  "proved": [
    "implies(u=0,y=0 and p=m and q=0)",
    "implies(u=1,y=D and p=0 and q=0)",
    "K2<=q^2"
  ],
  "assumptions": [
    "L>0",
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "implies(u=0,y=0 and p=m and q=0)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=1,y=D and p=0 and q=0)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "K2<=q^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.distance　同一静止障碍、同一纵向坐标的距离账

**FAILED**　关系不成立，左边 27/10，右边 11/5

最后一项仅按恒速 0.80 m/s 计算。若前缘、投影或目标改变，原距离账不能直接套用。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · FAILED**　第 1 步

~~~text
3.5-0.8=2.2
~~~

关系不成立，左边 27/10，右边 11/5

反例　{}

**数学关系 · VERIFIED**　第 2 步

~~~text
3.5-0.8=2.7
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
3.5-0.8-2.2=0.5
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
0.80*0.3=0.24
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.distance",
  "title": "同一静止障碍、同一纵向坐标的距离账",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "3.5-0.8=2.2",
    "3.5-0.8=2.7",
    "3.5-0.8-2.2=0.5",
    "0.80*0.3=0.24"
  ],
  "note": "最后一项仅按恒速 0.80 m/s 计算。若前缘、投影或目标改变，原距离账不能直接套用。",
  "proved": [
    "3.5-0.8=2.7",
    "3.5-0.8-2.2=0.5",
    "0.80*0.3=0.24"
  ],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "3.5-0.8=2.2",
      "status": "FAILED",
      "message": "关系不成立，左边 27/10，右边 11/5",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "27/10",
        "11/5"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "3.5-0.8=2.7",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "3.5-0.8-2.2=0.5",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "0.80*0.3=0.24",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.gate　示例曲线在整个区间都不超过门限吗

**FAILED**　关系不成立，左边 2560896169677102343407830801842176000000000000000000000000000000/628217476548625015565958149097662991037257655184689222022329961，右边 169/625

**反例或证据**

~~~json
{
  "u": "3/4"
}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · FAILED**　第 1 步

~~~text
K2<=0.52^2
~~~

关系不成立，左边 2560896169677102343407830801842176000000000000000000000000000000/628217476548625015565958149097662991037257655184689222022329961，右边 169/625

反例　{'u': '3/4'}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.gate",
  "title": "示例曲线在整个区间都不超过门限吗",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "1",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<=0.52^2"
  ],
  "note": "",
  "proved": [],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<=0.52^2",
      "status": "FAILED",
      "message": "关系不成立，左边 2560896169677102343407830801842176000000000000000000000000000000/628217476548625015565958149097662991037257655184689222022329961，右边 169/625",
      "witness": {
        "u": "3/4"
      },
      "reason": "counterexample",
      "sides": [
        "2560896169677102343407830801842176000000000000000000000000000000/628217476548625015565958149097662991037257655184689222022329961",
        "169/625"
      ]
    }
  ]
}
~~~

</details>


## A.lock　小于 2 m 就一定取到下限吗

**FAILED**　关系不成立，左边 19/20，右边 17/20

**反例或证据**

~~~json
{
  "s": "3/2",
  "r": "2"
}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · FAILED**　第 1 步

~~~text
h=0.85
~~~

关系不成立，左边 19/20，右边 17/20

反例　{'s': '3/2', 'r': '2'}

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(s=1.8 and r=2,h=1.25)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.lock",
  "title": "小于 2 m 就一定取到下限吗",
  "vars": [
    "s",
    "r"
  ],
  "assume": [
    "0<=s<2",
    "r>0.85"
  ],
  "let": {
    "h": "max(0.85,min(s-0.55,r))"
  },
  "steps": [
    "h=0.85",
    "implies(s=1.8 and r=2,h=1.25)"
  ],
  "note": "",
  "proved": [
    "implies(s=1.8 and r=2,h=1.25)"
  ],
  "assumptions": [
    "0<=s<2",
    "r>0.85"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "h=0.85",
      "status": "FAILED",
      "message": "关系不成立，左边 19/20，右边 17/20",
      "witness": {
        "s": "3/2",
        "r": "2"
      },
      "reason": "counterexample",
      "sides": [
        "19/20",
        "17/20"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(s=1.8 and r=2,h=1.25)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.peak085　长度 0.85 m 的全段峰值界

**VERIFIED**　2 步及相关运算条件全部通过

固定初始斜率为 -0.212556562。待证峰值区间为 (3.4721, 3.4722) 每米。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2<3.4722^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0.8506,K2>3.4721^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.peak085",
  "title": "长度 0.85 m 的全段峰值界",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "0.85",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<3.4722^2",
    "implies(u=0.8506,K2>3.4721^2)"
  ],
  "note": "固定初始斜率为 -0.212556562。待证峰值区间为 (3.4721, 3.4722) 每米。",
  "proved": [
    "K2<3.4722^2",
    "implies(u=0.8506,K2>3.4721^2)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<3.4722^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0.8506,K2>3.4721^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.peak100　长度 1 m 的全段峰值界

**VERIFIED**　2 步及相关运算条件全部通过

固定初始斜率为 -0.212556562。待证峰值区间为 (2.5663, 2.5664) 每米。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2<2.5664^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0.8395,K2>2.5663^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.peak100",
  "title": "长度 1 m 的全段峰值界",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "1",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<2.5664^2",
    "implies(u=0.8395,K2>2.5663^2)"
  ],
  "note": "固定初始斜率为 -0.212556562。待证峰值区间为 (2.5663, 2.5664) 每米。",
  "proved": [
    "K2<2.5664^2",
    "implies(u=0.8395,K2>2.5663^2)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<2.5664^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0.8395,K2>2.5663^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.peak105　长度 1.05 m 的全段峰值界

**VERIFIED**　2 步及相关运算条件全部通过

固定初始斜率为 -0.212556562。待证峰值区间为 (2.3398, 2.3399) 每米。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2<2.3399^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0.8361,K2>2.3398^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.peak105",
  "title": "长度 1.05 m 的全段峰值界",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "1.05",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<2.3399^2",
    "implies(u=0.8361,K2>2.3398^2)"
  ],
  "note": "固定初始斜率为 -0.212556562。待证峰值区间为 (2.3398, 2.3399) 每米。",
  "proved": [
    "K2<2.3399^2",
    "implies(u=0.8361,K2>2.3398^2)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<2.3399^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0.8361,K2>2.3398^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.peak165　长度 1.65 m 的全段峰值界

**VERIFIED**　2 步及相关运算条件全部通过

固定初始斜率为 -0.212556562。待证峰值区间为 (0.9529, 0.9530) 每米。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2<0.9530^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0.8055,K2>0.9529^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.peak165",
  "title": "长度 1.65 m 的全段峰值界",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "1.65",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<0.9530^2",
    "implies(u=0.8055,K2>0.9529^2)"
  ],
  "note": "固定初始斜率为 -0.212556562。待证峰值区间为 (0.9529, 0.9530) 每米。",
  "proved": [
    "K2<0.9530^2",
    "implies(u=0.8055,K2>0.9529^2)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<0.9530^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0.8055,K2>0.9529^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.peak295　长度 2.95 m 的全段峰值界

**VERIFIED**　2 步及相关运算条件全部通过

固定初始斜率为 -0.212556562。待证峰值区间为 (0.2599, 0.2600) 每米。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2<0.2600^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0.7653,K2>0.2599^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.peak295",
  "title": "长度 2.95 m 的全段峰值界",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "D": "-0.60",
    "L": "2.95",
    "m": "-0.212556562",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2<0.2600^2",
    "implies(u=0.7653,K2>0.2599^2)"
  ],
  "note": "固定初始斜率为 -0.212556562。待证峰值区间为 (0.2599, 0.2600) 每米。",
  "proved": [
    "K2<0.2600^2",
    "implies(u=0.7653,K2>0.2599^2)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2<0.2600^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0.7653,K2>0.2599^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.ramp　过渡段下限的精确触发条件

**VERIFIED**　5 步及相关运算条件全部通过

s 是障碍物前缘距离，r 是 req_ramp。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
implies(r>0.85, (h>0.85 or s<=1.40) and (s>1.40 or h=0.85))
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(r<=0.85,h=0.85)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
implies(s=1.60,0.85<=h<=1.05)
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
implies(s=2.20 and r>=1.65,h=1.65)
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
implies(s=3.5 and r>=2.95,h=2.95)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.ramp",
  "title": "过渡段下限的精确触发条件",
  "vars": [
    "s",
    "r"
  ],
  "assume": [
    "s>=0",
    "r>=0"
  ],
  "let": {
    "h": "max(0.85,min(s-0.55,r))"
  },
  "steps": [
    "implies(r>0.85, (h>0.85 or s<=1.40) and (s>1.40 or h=0.85))",
    "implies(r<=0.85,h=0.85)",
    "implies(s=1.60,0.85<=h<=1.05)",
    "implies(s=2.20 and r>=1.65,h=1.65)",
    "implies(s=3.5 and r>=2.95,h=2.95)"
  ],
  "note": "s 是障碍物前缘距离，r 是 req_ramp。",
  "proved": [
    "implies(r>0.85, (h>0.85 or s<=1.40) and (s>1.40 or h=0.85))",
    "implies(r<=0.85,h=0.85)",
    "implies(s=1.60,0.85<=h<=1.05)",
    "implies(s=2.20 and r>=1.65,h=1.65)",
    "implies(s=3.5 and r>=2.95,h=2.95)"
  ],
  "assumptions": [
    "s>=0",
    "r>=0"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "implies(r>0.85, (h>0.85 or s<=1.40) and (s>1.40 or h=0.85))",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(r<=0.85,h=0.85)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "implies(s=1.60,0.85<=h<=1.05)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "implies(s=2.20 and r>=1.65,h=1.65)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "implies(s=3.5 and r>=2.95,h=2.95)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.robust　给定短过渡区间的超限见证

**VERIFIED**　2 步及相关运算条件全部通过

只需证明一个曲线位置超限。这里的纵向位置为总过渡长度的 85%。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
K2>2.30^2
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
K2>0.52^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.robust",
  "title": "给定短过渡区间的超限见证",
  "vars": [
    "u",
    "L",
    "m"
  ],
  "assume": [
    "u=0.85",
    "0.85<=L<=1.05",
    "-0.213<=m<=-0.21"
  ],
  "let": {
    "D": "-0.60",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "K2>2.30^2",
    "K2>0.52^2"
  ],
  "note": "只需证明一个曲线位置超限。这里的纵向位置为总过渡长度的 85%。",
  "proved": [
    "K2>2.30^2",
    "K2>0.52^2"
  ],
  "assumptions": [
    "u=0.85",
    "0.85<=L<=1.05",
    "-0.213<=m<=-0.21"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "K2>2.30^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "K2>0.52^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.small　同样的起始姿态和长度，小横移不一定被淘汰

**VERIFIED**　5 步及相关运算条件全部通过

构造数学对照，未假定它属于真实 10 条候选。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
y=m*(u-u^3+u^4/2)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
q=-6*m*u*(1-u)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
abs(q)<=0.3195
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
5.774*abs(D)/L^2>0.52
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
K2<0.52^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.small",
  "title": "同样的起始姿态和长度，小横移不一定被淘汰",
  "vars": [
    "u",
    "m"
  ],
  "assume": [
    "0<=u<=1",
    "-0.213<=m<=-0.21"
  ],
  "let": {
    "L": "1",
    "D": "m*L/2",
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "y": "D*f+L*m*g",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L",
    "K2": "q^2/(1+p^2)^3"
  },
  "steps": [
    "y=m*(u-u^3+u^4/2)",
    "q=-6*m*u*(1-u)",
    "abs(q)<=0.3195",
    "5.774*abs(D)/L^2>0.52",
    "K2<0.52^2"
  ],
  "note": "构造数学对照，未假定它属于真实 10 条候选。",
  "proved": [
    "y=m*(u-u^3+u^4/2)",
    "q=-6*m*u*(1-u)",
    "abs(q)<=0.3195",
    "5.774*abs(D)/L^2>0.52",
    "K2<0.52^2"
  ],
  "assumptions": [
    "0<=u<=1",
    "-0.213<=m<=-0.21"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "y=m*(u-u^3+u^4/2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "q=-6*m*u*(1-u)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "abs(q)<=0.3195",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "5.774*abs(D)/L^2>0.52",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "K2<0.52^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.standard　零端点斜率五次基函数的二阶导峰值

**VERIFIED**　4 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
diff(diff(f,u),u)=60*u*(1-u)*(1-2*u)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
q^2<=100/3
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
(60*t*(1-t)*(1-2*t))^2=100/3
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
approx(sqrt(100/3),5.774,0.0005)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.standard",
  "title": "零端点斜率五次基函数的二阶导峰值",
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "q": "diff(diff(f,u),u)",
    "t": "(3-sqrt(3))/6"
  },
  "steps": [
    "diff(diff(f,u),u)=60*u*(1-u)*(1-2*u)",
    "q^2<=100/3",
    "(60*t*(1-t)*(1-2*t))^2=100/3",
    "approx(sqrt(100/3),5.774,0.0005)"
  ],
  "note": "",
  "proved": [
    "diff(diff(f,u),u)=60*u*(1-u)*(1-2*u)",
    "q^2<=100/3",
    "(60*t*(1-t)*(1-2*t))^2=100/3",
    "approx(sqrt(100/3),5.774,0.0005)"
  ],
  "assumptions": [
    "0<=u<=1"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "diff(diff(f,u),u)=60*u*(1-u)*(1-2*u)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "q^2<=100/3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "(60*t*(1-t)*(1-2*t))^2=100/3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "approx(sqrt(100/3),5.774,0.0005)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## A.terminal　只使用终点平行条件得到的横移必要界的数值

**VERIFIED**　3 步及相关运算条件全部通过

积分论证见核验说明。这里仅检验代入界值。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
0.52*L<1
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
0.31195<b<0.31196
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
b<0.60
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "A.terminal",
  "title": "只使用终点平行条件得到的横移必要界的数值",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1.05",
    "c": "0.52",
    "b": "(1-sqrt(1-(c*L)^2))/c"
  },
  "steps": [
    "0.52*L<1",
    "0.31195<b<0.31196",
    "b<0.60"
  ],
  "note": "积分论证见核验说明。这里仅检验代入界值。",
  "proved": [
    "0.52*L<1",
    "0.31195<b<0.31196",
    "b<0.60"
  ],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "0.52*L<1",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "0.31195<b<0.31196",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "b<0.60",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## B.bare　改用裸车半宽的净空上界

**VERIFIED**　2 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
gap<=0.045
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
gap<0.10
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "B.bare",
  "title": "改用裸车半宽的净空上界",
  "vars": [
    "d",
    "gap"
  ],
  "assume": [
    "0<=d<=0.415",
    "0<=gap<=max(0,d-0.370)"
  ],
  "let": {},
  "steps": [
    "gap<=0.045",
    "gap<0.10"
  ],
  "note": "",
  "proved": [
    "gap<=0.045",
    "gap<0.10"
  ],
  "assumptions": [
    "0<=d<=0.415",
    "0<=gap<=max(0,d-0.370)"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "gap<=0.045",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "gap<0.10",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## B.cause　靶点前移是这次向障碍侧反拉的原因

**UNKNOWN**　待形式化 unresolved("缺同版本代码、代价图、靶点索引及轨迹分项评分")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺同版本代码、代价图、靶点索引及轨迹分项评分")
~~~

待形式化 unresolved("缺同版本代码、代价图、靶点索引及轨迹分项评分")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "B.cause",
  "title": "靶点前移是这次向障碍侧反拉的原因",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "unresolved(\"缺同版本代码、代价图、靶点索引及轨迹分项评分\")"
  ],
  "note": "",
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "input",
      "title": "输入",
      "why": "第 1 步",
      "required": true,
      "statement": "unresolved(\"缺同版本代码、代价图、靶点索引及轨迹分项评分\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺同版本代码、代价图、靶点索引及轨迹分项评分\")"
    }
  ]
}
~~~

</details>


## B.clearance　同中心同障碍的圆与外包矩形距离界

**VERIFIED**　2 步及相关运算条件全部通过

连续几何，矩形包含半径 0.415 m 的同心圆。gap 为点到闭矩形的非负距离，上界来自集合包含。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
gap<=0
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
gap<0.10
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "B.clearance",
  "title": "同中心同障碍的圆与外包矩形距离界",
  "vars": [
    "d",
    "gap"
  ],
  "assume": [
    "0<=d<=0.415",
    "gap<=max(0,d-0.415)"
  ],
  "let": {},
  "steps": [
    "gap<=0",
    "gap<0.10"
  ],
  "note": "连续几何，矩形包含半径 0.415 m 的同心圆。gap 为点到闭矩形的非负距离，上界来自集合包含。",
  "proved": [
    "gap<=0",
    "gap<0.10"
  ],
  "assumptions": [
    "0<=d<=0.415",
    "gap<=max(0,d-0.415)"
  ],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "gap<=0",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "gap<0.10",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## C.cause　角减速上限放宽导致直线摇摆

**UNKNOWN**　待形式化 unresolved("缺闭环模型和保持其余参数不变的对照数据")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺闭环模型和保持其余参数不变的对照数据")
~~~

待形式化 unresolved("缺闭环模型和保持其余参数不变的对照数据")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "C.cause",
  "title": "角减速上限放宽导致直线摇摆",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "unresolved(\"缺闭环模型和保持其余参数不变的对照数据\")"
  ],
  "note": "",
  "proved": [],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L1",
      "kind": "input",
      "title": "输入",
      "why": "第 1 步",
      "required": true,
      "statement": "unresolved(\"缺闭环模型和保持其余参数不变的对照数据\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺闭环模型和保持其余参数不变的对照数据\")"
    }
  ]
}
~~~

</details>


## C.rates　时延位移、角速度减幅和理想回零时间

**VERIFIED**　5 步及相关运算条件全部通过

回零时间按初始角速度绝对值 0.20 rad/s 且持续达到限制值计算，不是闭环阻尼。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
0.8*0.240=0.192
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
0.35/0.20=1.75
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
0.42/0.30=1.4
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
0.20/0.20=1
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
approx(0.20/0.35,0.5714,0.00005)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "C.rates",
  "title": "时延位移、角速度减幅和理想回零时间",
  "vars": [],
  "assume": [],
  "let": {},
  "steps": [
    "0.8*0.240=0.192",
    "0.35/0.20=1.75",
    "0.42/0.30=1.4",
    "0.20/0.20=1",
    "approx(0.20/0.35,0.5714,0.00005)"
  ],
  "note": "回零时间按初始角速度绝对值 0.20 rad/s 且持续达到限制值计算，不是闭环阻尼。",
  "proved": [
    "0.8*0.240=0.192",
    "0.35/0.20=1.75",
    "0.42/0.30=1.4",
    "0.20/0.20=1",
    "approx(0.20/0.35,0.5714,0.00005)"
  ],
  "assumptions": [],
  "checks": [
    {
      "level": "L1",
      "kind": "assume",
      "title": "前提可满足性",
      "why": "前提存在可行输入",
      "required": true,
      "statement": "变量及前提",
      "status": "VERIFIED",
      "message": "可行"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "0.8*0.240=0.192",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "0.35/0.20=1.75",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "0.42/0.30=1.4",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "0.20/0.20=1",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "approx(0.20/0.35,0.5714,0.00005)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>
