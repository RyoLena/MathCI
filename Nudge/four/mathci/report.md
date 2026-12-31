# 数学推导验证报告

FAILED 10 · UNKNOWN 3 · VERIFIED 15

结果针对提交的形式化命题。通过项受上游假设约束。发布列保留最后一套有效版本。

| 编号 | 推导 | 本次版本 | 状态 | 发布 | 直接引用 |
|---|---|---:|---|---|---|
| T1.boundary | 任意初始斜率的六项边界条件 | 1 | VERIFIED | 1 |  |
| T1.coefficients | 两个基函数二阶导的全区间上界 | 1 | VERIFIED | 1 |  |
| T1.curved | 常曲率参考线的内侧偏移反例 | 1 | FAILED | — |  |
| T1.envelope | 1.8 m 截面所有候选的横移统一上限 | 1 | VERIFIED | 1 |  |
| T1.motion | 匀速正对接近的纵向相遇时间及位移 | 1 | VERIFIED | 1 |  |
| T1.position065 | 静态截面代入，目标偏移绝对值 0.65 m | 1 | VERIFIED | 1 |  |
| T1.position085 | 静态截面代入，目标偏移绝对值 0.85 m | 1 | FAILED | — |  |
| T1.position105 | 静态截面代入，目标偏移绝对值 1.05 m | 1 | FAILED | — |  |
| T1.ratio | 比值上确界是否只有 0.9949 | 1 | FAILED | — |  |
| T1.root | 保守不等式的正根及长度取下限 | 1 | VERIFIED | 1 |  |
| T1.samples | 端点都满足净空不代表区间内都满足 | 1 | FAILED | — |  |
| T1.scaling | 横移上界的缩放步骤及过渡结束后的边界 | 1 | VERIFIED | 1 |  |
| T1.shorter | 更短的曲线也满足 0.44 限值 | 1 | VERIFIED | 1 |  |
| T1.started085 | 沿用上一轮非零斜率的截面对照 085 | 1 | VERIFIED | 1 |  |
| T1.started105 | 沿用上一轮非零斜率的截面对照 105 | 1 | VERIFIED | 1 |  |
| T1.sum | 系数界合成与直线参考下的几何曲率界 | 1 | VERIFIED | 1 |  |
| T2.drift | 障碍静止时跟踪误差仍可侵蚀余量 | 1 | FAILED | — |  |
| T2.latch | 固定几何下截取原曲线后缀的保证 | 1 | VERIFIED | 1 |  |
| T2.merge | 复用和释放按并列条件解释时可能重叠 | 1 | FAILED | — |  |
| T2.stop | 失败后 MPPI 必能停稳 | 1 | UNKNOWN | — |  |
| T3.cpu | 零额外 CPU 开销 | 1 | UNKNOWN | — |  |
| T3.range | 直线同轴、地图居中、路点可用时的名义链路 | 1 | FAILED | — |  |
| T4.firstStep | 20 Hz 采样下的一步角速度需求 | 2 | VERIFIED | 2 |  |
| T4.horizon | 即使把过渡段拉满 5.6 m，三个候选的起点需求仍不同 | 1 | FAILED | — |  |
| T4.jerk | 起点右极限的角加速度 | 1 | VERIFIED | 1 |  |
| T4.lower | 由第一拍的斜率和二阶导界推得角速度下界 | 1 | VERIFIED | 1 |  |
| T4.rate | 按推荐长度生成的 0.65 m 横移 | 1 | FAILED | — |  |
| T4.zero | 直行摆动归零 | 1 | UNKNOWN | — |  |

## T1.boundary　任意初始斜率的六项边界条件

**VERIFIED**　4 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
y=y0+D*f+L*m*g
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0,y=y0 and p=m and q=0)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
implies(u=1,y=y0+D and p=0 and q=0)
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
q*L^2=D*diff(diff(f,u),u)+m*L*diff(diff(g,u),u)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.boundary",
  "title": "任意初始斜率的六项边界条件",
  "steps": [
    "y=y0+D*f+L*m*g",
    "implies(u=0,y=y0 and p=m and q=0)",
    "implies(u=1,y=y0+D and p=0 and q=0)",
    "q*L^2=D*diff(diff(f,u),u)+m*L*diff(diff(g,u),u)"
  ],
  "vars": [
    "y0",
    "m",
    "D",
    "L",
    "u"
  ],
  "assume": [
    "L>0",
    "0<=u<=1"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "c": "m*L",
    "y": "y0+c*u+(10*D-6*c)*u^3+(-15*D+8*c)*u^4+(6*D-3*c)*u^5",
    "p": "diff(y,u)/L",
    "q": "diff(p,u)/L"
  },
  "note": "",
  "proved": [
    "y=y0+D*f+L*m*g",
    "implies(u=0,y=y0 and p=m and q=0)",
    "implies(u=1,y=y0+D and p=0 and q=0)",
    "q*L^2=D*diff(diff(f,u),u)+m*L*diff(diff(g,u),u)"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "y=y0+D*f+L*m*g",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0,y=y0 and p=m and q=0)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "implies(u=1,y=y0+D and p=0 and q=0)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "q*L^2=D*diff(diff(f,u),u)+m*L*diff(diff(g,u),u)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.coefficients　两个基函数二阶导的全区间上界

**VERIFIED**　7 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
A=60*u*(1-u)*(1-2*u)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
B=-36*u+96*u^2-60*u^3
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
A^2<=100/3
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
100/3<5.78^2
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
B^2<3.94024^2
~~~

**数学关系 · VERIFIED**　第 6 步

~~~text
3.94023<abs(b0)<3.94024
~~~

**数学关系 · VERIFIED**　第 7 步

~~~text
3.94024<3.95
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.coefficients",
  "title": "两个基函数二阶导的全区间上界",
  "steps": [
    "A=60*u*(1-u)*(1-2*u)",
    "B=-36*u+96*u^2-60*u^3",
    "A^2<=100/3",
    "100/3<5.78^2",
    "B^2<3.94024^2",
    "3.94023<abs(b0)<3.94024",
    "3.94024<3.95"
  ],
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "g": "u-6*u^3+8*u^4-3*u^5",
    "A": "diff(diff(f,u),u)",
    "B": "diff(diff(g,u),u)",
    "t": "(8-sqrt(19))/15",
    "b0": "-36*t+96*t^2-60*t^3"
  },
  "note": "",
  "proved": [
    "A=60*u*(1-u)*(1-2*u)",
    "B=-36*u+96*u^2-60*u^3",
    "A^2<=100/3",
    "100/3<5.78^2",
    "B^2<3.94024^2",
    "3.94023<abs(b0)<3.94024",
    "3.94024<3.95"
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
      "statement": "A=60*u*(1-u)*(1-2*u)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "B=-36*u+96*u^2-60*u^3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "A^2<=100/3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "100/3<5.78^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "B^2<3.94024^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 6 步",
      "required": true,
      "statement": "3.94023<abs(b0)<3.94024",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 7 步",
      "required": true,
      "statement": "3.94024<3.95",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.curved　常曲率参考线的内侧偏移反例

**FAILED**　关系不成立，左边 9029531830525437410450214574647553347118572832499056175625000000000000000000/33461843223616436195701403783201425904360216609661429374471655960009195244729，右边 16129/62500

恒定参考曲率，内侧为正，起始斜率为零。曲率表达式由报告中的 Frenet 求导给出。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L**2) != 0

**定义域 · VERIFIED**　((a**2+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
0<a<1
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
abs(K)+0.44<0.508
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
abs(q)<0.44
~~~

**数学关系 · FAILED**　第 4 步

~~~text
K2<=0.508^2
~~~

关系不成立，左边 9029531830525437410450214574647553347118572832499056175625000000000000000000/33461843223616436195701403783201425904360216609661429374471655960009195244729，右边 16129/62500

反例　{}

**数学关系 · VERIFIED**　第 5 步

~~~text
0.51946^2<K2<0.51948^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.curved",
  "title": "常曲率参考线的内侧偏移反例",
  "steps": [
    "0<a<1",
    "abs(K)+0.44<0.508",
    "abs(q)<0.44",
    "K2<=0.508^2",
    "0.51946^2<K2<0.51948^2"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "K": "0.06",
    "y0": "0.45",
    "D": "0.20",
    "L": "sqrt(5.78*D/0.44)",
    "u": "0.21",
    "y": "y0+D*(10*u^3-15*u^4+6*u^5)",
    "p": "D*30*u^2*(1-u)^2/L",
    "q": "D*60*u*(1-u)*(1-2*u)/L^2",
    "a": "1-K*y",
    "K2": "(K*a^2+a*q+2*K*p^2)^2/(a^2+p^2)^3"
  },
  "note": "恒定参考曲率，内侧为正，起始斜率为零。曲率表达式由报告中的 Frenet 求导给出。",
  "proved": [
    "0<a<1",
    "abs(K)+0.44<0.508",
    "abs(q)<0.44",
    "0.51946^2<K2<0.51948^2"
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
      "why": "(L**2) != 0",
      "required": true,
      "statement": "定义",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((a**2+p**2)**3) != 0",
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
      "statement": "0<a<1",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "abs(K)+0.44<0.508",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "abs(q)<0.44",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "K2<=0.508^2",
      "status": "FAILED",
      "message": "关系不成立，左边 9029531830525437410450214574647553347118572832499056175625000000000000000000/33461843223616436195701403783201425904360216609661429374471655960009195244729，右边 16129/62500",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "9029531830525437410450214574647553347118572832499056175625000000000000000000/33461843223616436195701403783201425904360216609661429374471655960009195244729",
        "16129/62500"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "0.51946^2<K2<0.51948^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.envelope　1.8 m 截面所有候选的横移统一上限

**VERIFIED**　5 步及相关运算条件全部通过

初始斜率为零。过渡中用 |D|u²≤0.44s²/5.78，已完成时用 |D|≤0.44s²/5.78。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
f=u^2*P
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
P>=0
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
0.44*1.8^2*P/5.78<0.49576
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
0.44*1.8^2/5.78<0.49576
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
implies(d<=0.44*1.8^2/5.78, d<0.49576)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.envelope",
  "title": "1.8 m 截面所有候选的横移统一上限",
  "steps": [
    "f=u^2*P",
    "P>=0",
    "0.44*1.8^2*P/5.78<0.49576",
    "0.44*1.8^2/5.78<0.49576",
    "implies(d<=0.44*1.8^2/5.78, d<0.49576)"
  ],
  "vars": [
    "u",
    "d"
  ],
  "assume": [
    "0<=u<=1",
    "d>=0"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "P": "10*u-15*u^2+6*u^3"
  },
  "note": "初始斜率为零。过渡中用 |D|u²≤0.44s²/5.78，已完成时用 |D|≤0.44s²/5.78。",
  "proved": [
    "f=u^2*P",
    "P>=0",
    "0.44*1.8^2*P/5.78<0.49576",
    "0.44*1.8^2/5.78<0.49576",
    "implies(d<=0.44*1.8^2/5.78, d<0.49576)"
  ],
  "assumptions": [
    "0<=u<=1",
    "d>=0"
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
      "statement": "f=u^2*P",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "P>=0",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "0.44*1.8^2*P/5.78<0.49576",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "0.44*1.8^2/5.78<0.49576",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "implies(d<=0.44*1.8^2/5.78, d<0.49576)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.motion　匀速正对接近的纵向相遇时间及位移

**VERIFIED**　4 步及相关运算条件全部通过

假设纵向速度恒为 0.8 与 −0.7 m/s。仅作运动截面对照，不判断会车碰撞。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(t,1.46667,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
approx(s,1.17333,0.00001)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
s<1.8
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
0.44*s^2*(10*u-15*u^2+6*u^3)/5.78<0.211
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.motion",
  "title": "匀速正对接近的纵向相遇时间及位移",
  "steps": [
    "approx(t,1.46667,0.00001)",
    "approx(s,1.17333,0.00001)",
    "s<1.8",
    "0.44*s^2*(10*u-15*u^2+6*u^3)/5.78<0.211"
  ],
  "vars": [
    "u"
  ],
  "assume": [
    "0<=u<=1"
  ],
  "let": {
    "t": "2.2/1.5",
    "s": "0.80*t"
  },
  "note": "假设纵向速度恒为 0.8 与 −0.7 m/s。仅作运动截面对照，不判断会车碰撞。",
  "proved": [
    "approx(t,1.46667,0.00001)",
    "approx(s,1.17333,0.00001)",
    "s<1.8",
    "0.44*s^2*(10*u-15*u^2+6*u^3)/5.78<0.211"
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
      "statement": "approx(t,1.46667,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(s,1.17333,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "s<1.8",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "0.44*s^2*(10*u-15*u^2+6*u^3)/5.78<0.211",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.position065　静态截面代入，目标偏移绝对值 0.65 m

**VERIFIED**　4 步及相关运算条件全部通过

初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(L,2.92209,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
approx(y18,0.46138,0.00001)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
approx(y22,0.58468,0.00001)
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
approx(4.5-L,1.58,0.005)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.position065",
  "title": "静态截面代入，目标偏移绝对值 0.65 m",
  "steps": [
    "approx(L,2.92209,0.00001)",
    "approx(y18,0.46138,0.00001)",
    "approx(y22,0.58468,0.00001)",
    "approx(4.5-L,1.58,0.005)"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "0.65",
    "L": "max(0.60,sqrt(5.78*D/0.44))",
    "v": "1.8/L",
    "w": "2.2/L",
    "y18": "D*(10*v^3-15*v^4+6*v^5)",
    "y22": "D*(10*w^3-15*w^4+6*w^5)"
  },
  "note": "初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。",
  "proved": [
    "approx(L,2.92209,0.00001)",
    "approx(y18,0.46138,0.00001)",
    "approx(y22,0.58468,0.00001)",
    "approx(4.5-L,1.58,0.005)"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(L,2.92209,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(y18,0.46138,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "approx(y22,0.58468,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "approx(4.5-L,1.58,0.005)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.position085　静态截面代入，目标偏移绝对值 0.85 m

**FAILED**　关系不成立，左边 0.4863902125?，右边 3/5

初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(L,3.34154,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
approx(y18,0.48639,0.00001)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
approx(y22,0.66104,0.00001)
~~~

**数学关系 · FAILED**　第 4 步

~~~text
y18>0.60
~~~

关系不成立，左边 0.4863902125?，右边 3/5

反例　{}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.position085",
  "title": "静态截面代入，目标偏移绝对值 0.85 m",
  "steps": [
    "approx(L,3.34154,0.00001)",
    "approx(y18,0.48639,0.00001)",
    "approx(y22,0.66104,0.00001)",
    "y18>0.60"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "0.85",
    "L": "max(0.60,sqrt(5.78*D/0.44))",
    "v": "1.8/L",
    "w": "2.2/L",
    "y18": "D*(10*v^3-15*v^4+6*v^5)",
    "y22": "D*(10*w^3-15*w^4+6*w^5)"
  },
  "note": "初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。",
  "proved": [
    "approx(L,3.34154,0.00001)",
    "approx(y18,0.48639,0.00001)",
    "approx(y22,0.66104,0.00001)"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(L,3.34154,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(y18,0.48639,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "approx(y22,0.66104,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "y18>0.60",
      "status": "FAILED",
      "message": "关系不成立，左边 0.4863902125?，右边 3/5",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "0.4863902125?",
        "3/5"
      ]
    }
  ]
}
~~~

</details>


## T1.position105　静态截面代入，目标偏移绝对值 1.05 m

**FAILED**　关系不成立，左边 0.4948251115?，右边 3/5

初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(L,3.71392,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
approx(y18,0.49483,0.00001)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
approx(y22,0.70275,0.00001)
~~~

**数学关系 · FAILED**　第 4 步

~~~text
y18>0.60
~~~

关系不成立，左边 0.4948251115?，右边 3/5

反例　{}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.position105",
  "title": "静态截面代入，目标偏移绝对值 1.05 m",
  "steps": [
    "approx(L,3.71392,0.00001)",
    "approx(y18,0.49483,0.00001)",
    "approx(y22,0.70275,0.00001)",
    "y18>0.60"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "1.05",
    "L": "max(0.60,sqrt(5.78*D/0.44))",
    "v": "1.8/L",
    "w": "2.2/L",
    "y18": "D*(10*v^3-15*v^4+6*v^5)",
    "y22": "D*(10*w^3-15*w^4+6*w^5)"
  },
  "note": "初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。",
  "proved": [
    "approx(L,3.71392,0.00001)",
    "approx(y18,0.49483,0.00001)",
    "approx(y22,0.70275,0.00001)"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(L,3.71392,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(y18,0.49483,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "approx(y22,0.70275,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "y18>0.60",
      "status": "FAILED",
      "message": "关系不成立，左边 0.4948251115?，右边 3/5",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "0.4948251115?",
        "3/5"
      ]
    }
  ]
}
~~~

</details>


## T1.ratio　比值上确界是否只有 0.9949

**FAILED**　关系不成立，左边 5.7735026918?，右边 2875261/500000

令初始斜率为零，D 非零，取标准基函数二阶导的极值点。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
A^2=100/3
~~~

**数学关系 · FAILED**　第 2 步

~~~text
abs(A)<=0.9949*5.78
~~~

关系不成立，左边 5.7735026918?，右边 2875261/500000

反例　{}

**数学关系 · VERIFIED**　第 3 步

~~~text
0.99887<abs(A)/5.78<0.99888
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.ratio",
  "title": "比值上确界是否只有 0.9949",
  "steps": [
    "A^2=100/3",
    "abs(A)<=0.9949*5.78",
    "0.99887<abs(A)/5.78<0.99888"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "t": "(3-sqrt(3))/6",
    "A": "60*t*(1-t)*(1-2*t)"
  },
  "note": "令初始斜率为零，D 非零，取标准基函数二阶导的极值点。",
  "proved": [
    "A^2=100/3",
    "0.99887<abs(A)/5.78<0.99888"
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
      "statement": "A^2=100/3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "abs(A)<=0.9949*5.78",
      "status": "FAILED",
      "message": "关系不成立，左边 5.7735026918?，右边 2875261/500000",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "5.7735026918?",
        "2875261/500000"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "0.99887<abs(A)/5.78<0.99888",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.root　保守不等式的正根及长度取下限

**VERIFIED**　5 步及相关运算条件全部通过

A=5.78|D|，B=3.95|m|。A=B=0 时非负根为 0。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　B**2+4*0.44*A >= 0

**数学关系 · VERIFIED**　第 1 步

~~~text
r>=0
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
0.44*r^2=B*r+A
~~~

**定义域 · VERIFIED**　(L**2) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 3 步

~~~text
implies(L>=r, A/L^2+B/L<=0.44)
~~~

**定义域 · VERIFIED**　(L**2) != 0

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 4 步

~~~text
implies(L<r,A/L^2+B/L>0.44)
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
h>=0.60 and h>=r
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.root",
  "title": "保守不等式的正根及长度取下限",
  "steps": [
    "r>=0",
    "0.44*r^2=B*r+A",
    "implies(L>=r, A/L^2+B/L<=0.44)",
    "implies(L<r,A/L^2+B/L>0.44)",
    "h>=0.60 and h>=r"
  ],
  "vars": [
    "A",
    "B",
    "L"
  ],
  "assume": [
    "A>=0",
    "B>=0",
    "L>0"
  ],
  "let": {
    "r": "(B+sqrt(B^2+4*0.44*A))/(2*0.44)",
    "h": "max(0.60,r)"
  },
  "note": "A=5.78|D|，B=3.95|m|。A=B=0 时非负根为 0。",
  "proved": [
    "r>=0",
    "0.44*r^2=B*r+A",
    "implies(L>=r, A/L^2+B/L<=0.44)",
    "implies(L<r,A/L^2+B/L>0.44)",
    "h>=0.60 and h>=r"
  ],
  "assumptions": [
    "A>=0",
    "B>=0",
    "L>0"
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
      "why": "B**2+4*0.44*A >= 0",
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
      "statement": "r>=0",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "0.44*r^2=B*r+A",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L**2) != 0",
      "required": true,
      "statement": "implies(L>=r, A/L^2+B/L<=0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "implies(L>=r, A/L^2+B/L<=0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "implies(L>=r, A/L^2+B/L<=0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L**2) != 0",
      "required": true,
      "statement": "implies(L<r,A/L^2+B/L>0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L) != 0",
      "required": true,
      "statement": "implies(L<r,A/L^2+B/L>0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "implies(L<r,A/L^2+B/L>0.44)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "h>=0.60 and h>=r",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.samples　端点都满足净空不代表区间内都满足

**FAILED**　关系不成立，左边 1/20，右边 1/10

一维点到静态障碍的距离。

**反例或证据**

~~~json
{
  "t": "5/8"
}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
implies(t=0 or t=1,g>=0.1)
~~~

**数学关系 · FAILED**　第 2 步

~~~text
g>=0.1
~~~

关系不成立，左边 1/20，右边 1/10

反例　{'t': '5/8'}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.samples",
  "title": "端点都满足净空不代表区间内都满足",
  "steps": [
    "implies(t=0 or t=1,g>=0.1)",
    "g>=0.1"
  ],
  "vars": [
    "t"
  ],
  "assume": [
    "0<=t<=1"
  ],
  "let": {
    "g": "abs(0.40*t-0.20)"
  },
  "note": "一维点到静态障碍的距离。",
  "proved": [
    "implies(t=0 or t=1,g>=0.1)"
  ],
  "assumptions": [
    "0<=t<=1"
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
      "statement": "implies(t=0 or t=1,g>=0.1)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "g>=0.1",
      "status": "FAILED",
      "message": "关系不成立，左边 1/20，右边 1/10",
      "witness": {
        "t": "5/8"
      },
      "reason": "counterexample",
      "sides": [
        "1/20",
        "1/10"
      ]
    }
  ]
}
~~~

</details>


## T1.scaling　横移上界的缩放步骤及过渡结束后的边界

**VERIFIED**　2 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
d*u^2<=0.44*s^2/5.78
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(L<=1.8,d<=0.44*1.8^2/5.78)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.scaling",
  "title": "横移上界的缩放步骤及过渡结束后的边界",
  "steps": [
    "d*u^2<=0.44*s^2/5.78",
    "implies(L<=1.8,d<=0.44*1.8^2/5.78)"
  ],
  "vars": [
    "d",
    "s",
    "L"
  ],
  "assume": [
    "L>0",
    "s>=0",
    "d>=0",
    "5.78*d<=0.44*L^2"
  ],
  "let": {
    "u": "s/L"
  },
  "note": "",
  "proved": [
    "d*u^2<=0.44*s^2/5.78",
    "implies(L<=1.8,d<=0.44*1.8^2/5.78)"
  ],
  "assumptions": [
    "L>0",
    "s>=0",
    "d>=0",
    "5.78*d<=0.44*L^2"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "d*u^2<=0.44*s^2/5.78",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(L<=1.8,d<=0.44*1.8^2/5.78)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.shorter　更短的曲线也满足 0.44 限值

**VERIFIED**　2 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · VERIFIED**　f 起点斜率

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**数学关系 · VERIFIED**　第 1 步

~~~text
0.44*L^2<5.78*D
~~~

**全区间峰值 · VERIFIED**　第 2 步

~~~text
approx(peak_abs(curvature(f)),0.42637,0.00001)
~~~

几何曲率绝对峰值在 0.42637 至 0.42638 之间，提交值 0.42637，允许绝对误差 1e-05

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.shorter",
  "title": "更短的曲线也满足 0.44 限值",
  "steps": [
    "0.44*L^2<5.78*D",
    "approx(peak_abs(curvature(f)),0.42637,0.00001)"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "0.65",
    "L": "2.90"
  },
  "note": "",
  "curves": {
    "f": {
      "arg": "s",
      "interval": [
        "0",
        "L"
      ],
      "degree": 5,
      "start": [
        "0",
        "0",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ]
    }
  },
  "proved": [
    "0.44*L^2<5.78*D",
    "approx(peak_abs(curvature(f)),0.42637,0.00001)"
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
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 起点函数值",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "起点函数值实际为 0，边界要求 0"
    },
    {
      "level": "L2",
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 起点斜率",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "起点斜率实际为 0，边界要求 0"
    },
    {
      "level": "L2",
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 起点二阶导",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "起点二阶导实际为 0，边界要求 0"
    },
    {
      "level": "L2",
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 终点函数值",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "终点函数值实际为 0.65，边界要求 0.65"
    },
    {
      "level": "L2",
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 终点斜率",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "终点斜率实际为 0，边界要求 0"
    },
    {
      "level": "L2",
      "kind": "endpoint",
      "title": "曲线边界",
      "why": "f 终点二阶导",
      "required": true,
      "statement": "曲线边界",
      "status": "VERIFIED",
      "message": "终点二阶导实际为 0，边界要求 0"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "0.44*L^2<5.78*D",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "peak",
      "title": "全区间峰值",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(peak_abs(curvature(f)),0.42637,0.00001)",
      "status": "VERIFIED",
      "message": "几何曲率绝对峰值在 0.42637 至 0.42638 之间，提交值 0.42637，允许绝对误差 1e-05",
      "peak": [
        "0.42637",
        "0.42638"
      ],
      "rhs": "42637/100000",
      "tolerance": "1/100000",
      "coefficients": [
        "0",
        "0",
        "0",
        "6500/24389",
        "-97500/707281",
        "390000/20511149"
      ]
    }
  ]
}
~~~

</details>


## T1.started085　沿用上一轮非零斜率的截面对照 085

**VERIFIED**　2 步及相关运算条件全部通过

偏移向右取绝对值，已偏出 0.05 m，m 取 tan(12°) 的近似值。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(y,0.49719,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
y<0.60
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.started085",
  "title": "沿用上一轮非零斜率的截面对照 085",
  "steps": [
    "approx(y,0.49719,0.00001)",
    "y<0.60"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "0.8",
    "m": "0.212556562",
    "L": "(3.95*m+sqrt((3.95*m)^2+4*0.44*5.78*D))/(2*0.44)",
    "u": "1.8/L",
    "y": "0.05+D*(10*u^3-15*u^4+6*u^5)+L*m*(u-6*u^3+8*u^4-3*u^5)"
  },
  "note": "偏移向右取绝对值，已偏出 0.05 m，m 取 tan(12°) 的近似值。",
  "proved": [
    "approx(y,0.49719,0.00001)",
    "y<0.60"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(y,0.49719,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "y<0.60",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.started105　沿用上一轮非零斜率的截面对照 105

**VERIFIED**　2 步及相关运算条件全部通过

偏移向右取绝对值，已偏出 0.05 m，m 取 tan(12°) 的近似值。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(y,0.53144,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
y<0.60
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.started105",
  "title": "沿用上一轮非零斜率的截面对照 105",
  "steps": [
    "approx(y,0.53144,0.00001)",
    "y<0.60"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "1.0",
    "m": "0.212556562",
    "L": "(3.95*m+sqrt((3.95*m)^2+4*0.44*5.78*D))/(2*0.44)",
    "u": "1.8/L",
    "y": "0.05+D*(10*u^3-15*u^4+6*u^5)+L*m*(u-6*u^3+8*u^4-3*u^5)"
  },
  "note": "偏移向右取绝对值，已偏出 0.05 m，m 取 tan(12°) 的近似值。",
  "proved": [
    "approx(y,0.53144,0.00001)",
    "y<0.60"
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
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(y,0.53144,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "y<0.60",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T1.sum　系数界合成与直线参考下的几何曲率界

**VERIFIED**　2 步及相关运算条件全部通过

取 x=D/L²，y=m/L。第二项只适用直线图线。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
abs(x*a+y*b)<=5.78*abs(x)+3.95*abs(y)
~~~

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 2 步

~~~text
q^2/(1+p^2)^3<=q^2
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T1.sum",
  "title": "系数界合成与直线参考下的几何曲率界",
  "steps": [
    "abs(x*a+y*b)<=5.78*abs(x)+3.95*abs(y)",
    "q^2/(1+p^2)^3<=q^2"
  ],
  "vars": [
    "a",
    "b",
    "x",
    "y",
    "p",
    "q"
  ],
  "assume": [
    "a*a<=100/3",
    "abs(b)<=3.95"
  ],
  "let": {},
  "note": "取 x=D/L²，y=m/L。第二项只适用直线图线。",
  "proved": [
    "abs(x*a+y*b)<=5.78*abs(x)+3.95*abs(y)",
    "q^2/(1+p^2)^3<=q^2"
  ],
  "assumptions": [
    "a*a<=100/3",
    "abs(b)<=3.95"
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
      "statement": "abs(x*a+y*b)<=5.78*abs(x)+3.95*abs(y)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "((1+p**2)**3) != 0",
      "required": true,
      "statement": "q^2/(1+p^2)^3<=q^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "q^2/(1+p^2)^3<=q^2",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T2.drift　障碍静止时跟踪误差仍可侵蚀余量

**FAILED**　关系不成立，左边 2/25，右边 1/10

固定直墙，实际车体向墙偏移 3 cm。区分原路径名义净空与实际车体净空。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
nominal>=0.10
~~~

**数学关系 · FAILED**　第 2 步

~~~text
actual>=0.10
~~~

关系不成立，左边 2/25，右边 1/10

反例　{}

**数学关系 · VERIFIED**　第 3 步

~~~text
actual=0.08
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T2.drift",
  "title": "障碍静止时跟踪误差仍可侵蚀余量",
  "steps": [
    "nominal>=0.10",
    "actual>=0.10",
    "actual=0.08"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "nominal": "0.11",
    "toward": "0.03",
    "actual": "nominal-toward"
  },
  "note": "固定直墙，实际车体向墙偏移 3 cm。区分原路径名义净空与实际车体净空。",
  "proved": [
    "nominal>=0.10",
    "actual=0.08"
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
      "statement": "nominal>=0.10",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "actual>=0.10",
      "status": "FAILED",
      "message": "关系不成立，左边 2/25，右边 1/10",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "2/25",
        "1/10"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "actual=0.08",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T2.latch　固定几何下截取原曲线后缀的保证

**VERIFIED**　1 步及相关运算条件全部通过

条件命题，原线整段同一净空函数已满足条件，截取没有新增连接段。

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
implies(s>=cut,clearance>=0.1)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T2.latch",
  "title": "固定几何下截取原曲线后缀的保证",
  "steps": [
    "implies(s>=cut,clearance>=0.1)"
  ],
  "vars": [
    "s",
    "cut",
    "clearance"
  ],
  "assume": [
    "0<=s<=1",
    "0<=cut<=1",
    "clearance>=0.1"
  ],
  "let": {},
  "note": "条件命题，原线整段同一净空函数已满足条件，截取没有新增连接段。",
  "proved": [
    "implies(s>=cut,clearance>=0.1)"
  ],
  "assumptions": [
    "0<=s<=1",
    "0<=cut<=1",
    "clearance>=0.1"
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
      "statement": "implies(s>=cut,clearance>=0.1)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T2.merge　复用和释放按并列条件解释时可能重叠

**FAILED**　关系不成立

有锁存时复用条件为 safe，释放条件为 free 且 back。需要声明优先级。

**反例或证据**

~~~json
{
  "safe": "1",
  "free": "1",
  "back": "1"
}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · FAILED**　第 1 步

~~~text
not (safe=1 and free=1 and back=1)
~~~

关系不成立

反例　{'safe': '1', 'free': '1', 'back': '1'}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T2.merge",
  "title": "复用和释放按并列条件解释时可能重叠",
  "steps": [
    "not (safe=1 and free=1 and back=1)"
  ],
  "vars": [
    "safe",
    "free",
    "back"
  ],
  "assume": [
    "safe=0 or safe=1",
    "free=0 or free=1",
    "back=0 or back=1"
  ],
  "let": {},
  "note": "有锁存时复用条件为 safe，释放条件为 free 且 back。需要声明优先级。",
  "proved": [],
  "assumptions": [
    "safe=0 or safe=1",
    "free=0 or free=1",
    "back=0 or back=1"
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
      "statement": "not (safe=1 and free=1 and back=1)",
      "status": "FAILED",
      "message": "关系不成立",
      "witness": {
        "safe": "1",
        "free": "1",
        "back": "1"
      },
      "reason": "counterexample"
    }
  ]
}
~~~

</details>


## T2.stop　失败后 MPPI 必能停稳

**UNKNOWN**　待形式化 unresolved("缺制动轨迹、时延、可用距离及执行反馈")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺制动轨迹、时延、可用距离及执行反馈")
~~~

待形式化 unresolved("缺制动轨迹、时延、可用距离及执行反馈")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T2.stop",
  "title": "失败后 MPPI 必能停稳",
  "steps": [
    "unresolved(\"缺制动轨迹、时延、可用距离及执行反馈\")"
  ],
  "vars": [],
  "assume": [],
  "let": {},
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
      "statement": "unresolved(\"缺制动轨迹、时延、可用距离及执行反馈\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺制动轨迹、时延、可用距离及执行反馈\")"
    }
  ]
}
~~~

</details>


## T3.cpu　零额外 CPU 开销

**UNKNOWN**　待形式化 unresolved("缺同场景耗时与处理量对照")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺同场景耗时与处理量对照")
~~~

待形式化 unresolved("缺同场景耗时与处理量对照")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T3.cpu",
  "title": "零额外 CPU 开销",
  "steps": [
    "unresolved(\"缺同场景耗时与处理量对照\")"
  ],
  "vars": [],
  "assume": [],
  "let": {},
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
      "statement": "unresolved(\"缺同场景耗时与处理量对照\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺同场景耗时与处理量对照\")"
    }
  ]
}
~~~

</details>


## T3.range　直线同轴、地图居中、路点可用时的名义链路

**FAILED**　关系不成立，左边 4/5，右边 1

理想连续上限。前置 0.5 m 仅在观测原点实际位于雷达时成立。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
old=4.8 and new=5.6
~~~

**数学关系 · FAILED**　第 2 步

~~~text
new-old=1
~~~

关系不成立，左边 4/5，右边 1

反例　{}

**数学关系 · VERIFIED**　第 3 步

~~~text
new-old=0.8
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
gain=8/15
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
min(6,0.50+5.8)-min(6,0.50+5)=0.5
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T3.range",
  "title": "直线同轴、地图居中、路点可用时的名义链路",
  "steps": [
    "old=4.8 and new=5.6",
    "new-old=1",
    "new-old=0.8",
    "gain=8/15",
    "min(6,0.50+5.8)-min(6,0.50+5)=0.5"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "old": "min(6,min(0.50+5,min(5,4.8)))",
    "new": "min(6,min(0.50+5.8,min(5.8,5.6)))",
    "gain": "(new-old)/1.5"
  },
  "note": "理想连续上限。前置 0.5 m 仅在观测原点实际位于雷达时成立。",
  "proved": [
    "old=4.8 and new=5.6",
    "new-old=0.8",
    "gain=8/15",
    "min(6,0.50+5.8)-min(6,0.50+5)=0.5"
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
      "statement": "old=4.8 and new=5.6",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "new-old=1",
      "status": "FAILED",
      "message": "关系不成立，左边 4/5，右边 1",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "4/5",
        "1"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "new-old=0.8",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "gain=8/15",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "min(6,0.50+5.8)-min(6,0.50+5)=0.5",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T4.firstStep　20 Hz 采样下的一步角速度需求

**VERIFIED**　5 步及相关运算条件全部通过

一个周期实际弧长 0.04 m，按导数界投影到纵向。理想切线跟踪，不是车辆实测。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L**2) != 0

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
p<=0.42 and p>=0
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
0.04^2>0.036^2*(1+0.42^2)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
0.036>0.012*L and 0.04<0.014*L
~~~

**数学关系 · VERIFIED**　第 4 步

~~~text
implies(0.012<=u<=0.014, p<=0.002 and q>=0.052)
~~~

**数学关系 · VERIFIED**　第 5 步

~~~text
0.041>0.30*0.05
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.firstStep",
  "title": "20 Hz 采样下的一步角速度需求",
  "steps": [
    "p<=0.42 and p>=0",
    "0.04^2>0.036^2*(1+0.42^2)",
    "0.036>0.012*L and 0.04<0.014*L",
    "implies(0.012<=u<=0.014, p<=0.002 and q>=0.052)",
    "0.041>0.30*0.05"
  ],
  "vars": [
    "u",
    "L"
  ],
  "assume": [
    "0<=u<=1",
    "2.922<=L<=2.923"
  ],
  "let": {
    "p": "0.65*30*u^2*(1-u)^2/L",
    "q": "0.65*60*u*(1-u)*(1-2*u)/L^2",
    "omega2": "0.80^2*q^2/(1+p^2)^3"
  },
  "note": "一个周期实际弧长 0.04 m，按导数界投影到纵向。理想切线跟踪，不是车辆实测。",
  "proved": [
    "p<=0.42 and p>=0",
    "0.04^2>0.036^2*(1+0.42^2)",
    "0.036>0.012*L and 0.04<0.014*L",
    "implies(0.012<=u<=0.014, p<=0.002 and q>=0.052)",
    "0.041>0.30*0.05"
  ],
  "assumptions": [
    "0<=u<=1",
    "2.922<=L<=2.923"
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
      "why": "(L**2) != 0",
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
      "statement": "p<=0.42 and p>=0",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "0.04^2>0.036^2*(1+0.42^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "0.036>0.012*L and 0.04<0.014*L",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "implies(0.012<=u<=0.014, p<=0.002 and q>=0.052)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "0.041>0.30*0.05",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T4.horizon　即使把过渡段拉满 5.6 m，三个候选的起点需求仍不同

**FAILED**　关系不成立，左边 255/1372，右边 3/20

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(a*0.65,0.14213,0.00001)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
approx(a*0.85,0.18586,0.00001)
~~~

**数学关系 · VERIFIED**　第 3 步

~~~text
approx(a*1.05,0.22959,0.00001)
~~~

**数学关系 · FAILED**　第 4 步

~~~text
a*0.85<0.15
~~~

关系不成立，左边 255/1372，右边 3/20

反例　{}

**数学关系 · FAILED**　第 5 步

~~~text
a*1.05<0.15
~~~

关系不成立，左边 45/196，右边 3/20

反例　{}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.horizon",
  "title": "即使把过渡段拉满 5.6 m，三个候选的起点需求仍不同",
  "steps": [
    "approx(a*0.65,0.14213,0.00001)",
    "approx(a*0.85,0.18586,0.00001)",
    "approx(a*1.05,0.22959,0.00001)",
    "a*0.85<0.15",
    "a*1.05<0.15"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "a": "60*0.8^2/5.6^3"
  },
  "note": "",
  "proved": [
    "approx(a*0.65,0.14213,0.00001)",
    "approx(a*0.85,0.18586,0.00001)",
    "approx(a*1.05,0.22959,0.00001)"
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
      "statement": "approx(a*0.65,0.14213,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "approx(a*0.85,0.18586,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "approx(a*1.05,0.22959,0.00001)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "a*0.85<0.15",
      "status": "FAILED",
      "message": "关系不成立，左边 255/1372，右边 3/20",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "255/1372",
        "3/20"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 5 步",
      "required": true,
      "statement": "a*1.05<0.15",
      "status": "FAILED",
      "message": "关系不成立，左边 45/196，右边 3/20",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "45/196",
        "3/20"
      ]
    }
  ]
}
~~~

</details>


## T4.jerk　起点右极限的角加速度

**VERIFIED**　2 步及相关运算条件全部通过

直线参考，起始斜率为零，沿实际曲线弧长恒速，车体朝向取曲线切线。

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　(L) != 0

**定义域 · VERIFIED**　((1+p**2)**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
implies(u=0,p=0 and q=0 and j*L^3=60*D)
~~~

**数学关系 · VERIFIED**　第 2 步

~~~text
implies(u=0,az*L^3=60*D*v^2)
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.jerk",
  "title": "起点右极限的角加速度",
  "steps": [
    "implies(u=0,p=0 and q=0 and j*L^3=60*D)",
    "implies(u=0,az*L^3=60*D*v^2)"
  ],
  "vars": [
    "u",
    "L",
    "D",
    "v"
  ],
  "assume": [
    "L>0",
    "0<=u<=1",
    "v>0"
  ],
  "let": {
    "f": "10*u^3-15*u^4+6*u^5",
    "p": "D*diff(f,u)/L",
    "q": "diff(p,u)/L",
    "j": "diff(q,u)/L",
    "az": "v^2*((1+p^2)*j-3*p*q^2)/(1+p^2)^3"
  },
  "note": "直线参考，起始斜率为零，沿实际曲线弧长恒速，车体朝向取曲线切线。",
  "proved": [
    "implies(u=0,p=0 and q=0 and j*L^3=60*D)",
    "implies(u=0,az*L^3=60*D*v^2)"
  ],
  "assumptions": [
    "L>0",
    "0<=u<=1",
    "v>0"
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
      "statement": "implies(u=0,p=0 and q=0 and j*L^3=60*D)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "implies(u=0,az*L^3=60*D*v^2)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T4.lower　由第一拍的斜率和二阶导界推得角速度下界

**VERIFIED**　1 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**数学关系 · VERIFIED**　第 1 步

~~~text
0.80^2*q^2>0.041^2*(1+p^2)^3
~~~

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.lower",
  "title": "由第一拍的斜率和二阶导界推得角速度下界",
  "steps": [
    "0.80^2*q^2>0.041^2*(1+p^2)^3"
  ],
  "vars": [
    "p",
    "q"
  ],
  "assume": [
    "0<=p<=0.002",
    "q>=0.052"
  ],
  "let": {},
  "note": "",
  "proved": [
    "0.80^2*q^2>0.041^2*(1+p^2)^3"
  ],
  "assumptions": [
    "0<=p<=0.002",
    "q>=0.052"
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
      "statement": "0.80^2*q^2>0.041^2*(1+p^2)^3",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    }
  ]
}
~~~

</details>


## T4.rate　按推荐长度生成的 0.65 m 横移

**FAILED**　关系不成立，左边 1.0003726349?，右边 3/20

比较起点角加速度绝对值。初始角速度为零时，实际采用的增减幅分支另需核对。

**反例或证据**

~~~json
{}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**定义域 · VERIFIED**　(L**3) != 0

**数学关系 · VERIFIED**　第 1 步

~~~text
1.00037<az<1.00038
~~~

**数学关系 · FAILED**　第 2 步

~~~text
az<=0.15
~~~

关系不成立，左边 1.0003726349?，右边 3/20

反例　{}

**数学关系 · FAILED**　第 3 步

~~~text
az<=0.30
~~~

关系不成立，左边 1.0003726349?，右边 3/10

反例　{}

**数学关系 · FAILED**　第 4 步

~~~text
az<=0.20
~~~

关系不成立，左边 1.0003726349?，右边 1/5

反例　{}

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.rate",
  "title": "按推荐长度生成的 0.65 m 横移",
  "steps": [
    "1.00037<az<1.00038",
    "az<=0.15",
    "az<=0.30",
    "az<=0.20"
  ],
  "vars": [],
  "assume": [],
  "let": {
    "D": "0.65",
    "L": "sqrt(5.78*D/0.44)",
    "az": "60*D*0.80^2/L^3"
  },
  "note": "比较起点角加速度绝对值。初始角速度为零时，实际采用的增减幅分支另需核对。",
  "proved": [
    "1.00037<az<1.00038"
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
      "level": "L1",
      "kind": "domain",
      "title": "定义域",
      "why": "(L**3) != 0",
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
      "statement": "1.00037<az<1.00038",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 2 步",
      "required": true,
      "statement": "az<=0.15",
      "status": "FAILED",
      "message": "关系不成立，左边 1.0003726349?，右边 3/20",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "1.0003726349?",
        "3/20"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 3 步",
      "required": true,
      "statement": "az<=0.30",
      "status": "FAILED",
      "message": "关系不成立，左边 1.0003726349?，右边 3/10",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "1.0003726349?",
        "3/10"
      ]
    },
    {
      "level": "L2",
      "kind": "relation",
      "title": "数学关系",
      "why": "第 4 步",
      "required": true,
      "statement": "az<=0.20",
      "status": "FAILED",
      "message": "关系不成立，左边 1.0003726349?，右边 1/5",
      "witness": {},
      "reason": "counterexample",
      "sides": [
        "1.0003726349?",
        "1/5"
      ]
    }
  ]
}
~~~

</details>


## T4.zero　直行摆动归零

**UNKNOWN**　待形式化 unresolved("缺闭环模型、测量指标与相同工况对照")

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　第 1 步

~~~text
unresolved("缺闭环模型、测量指标与相同工况对照")
~~~

待形式化 unresolved("缺闭环模型、测量指标与相同工况对照")

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "T4.zero",
  "title": "直行摆动归零",
  "steps": [
    "unresolved(\"缺闭环模型、测量指标与相同工况对照\")"
  ],
  "vars": [],
  "assume": [],
  "let": {},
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
      "statement": "unresolved(\"缺闭环模型、测量指标与相同工况对照\")",
      "status": "UNKNOWN",
      "message": "待形式化 unresolved(\"缺闭环模型、测量指标与相同工况对照\")"
    }
  ]
}
~~~

</details>
