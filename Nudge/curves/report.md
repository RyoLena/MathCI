# 数学推导验证报告

FAILED 3 · UNKNOWN 2 · VERIFIED 1

结果针对提交的形式化命题。通过项受上游假设约束。发布列保留最后一套有效版本。

| 编号 | 推导 | 本次版本 | 状态 | 发布 | 直接引用 |
|---|---|---:|---|---|---|
| Curve.candidate | 显式提交零斜率五次式的对照 | 1 | FAILED | — |  |
| Curve.correct | 保留初始斜率的曲线与近似峰值 | 1 | VERIFIED | 1 |  |
| Curve.identify | 直接比较曲率绝对峰值与二阶导绝对峰值 | 1 | FAILED | — |  |
| Curve.incomplete | 仅提供位移、初始斜率和五次条件 | 1 | UNKNOWN | — |  |
| Curve.original | 只提交完整边界与原估算式 | 1 | FAILED | — |  |
| Curve.substitution | 数值代入不足以证明曲线峰值 | 1 | UNKNOWN | — |  |

## Curve.candidate　显式提交零斜率五次式的对照

**FAILED**　起点斜率实际为 0，边界要求 -0.212556562

这条中间式是根据常用五次曲线构造的对照，未提供实际源码。

**反例或证据**

~~~json
{
  "s": "0",
  "actual": "0",
  "expected": "-106278281/500000000"
}
~~~

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · FAILED**　f 起点斜率

~~~text
曲线边界
~~~

起点斜率实际为 0，边界要求 -0.212556562

反例　{'s': '0', 'actual': '0', 'expected': '-106278281/500000000'}

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**全区间峰值 · FAILED**　第 1 步

~~~text
approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)
~~~

几何曲率绝对峰值在 2.84050 至 2.84051 之间，提交值 3.4644，允许绝对误差 0.005

**差异诊断 · INFO**　对照结果仅提示可能的推导来源

符合容差的对照为原曲线的二阶导、仅将起点斜率置零后的二阶导

- 原曲线的二阶导　3.46410 至 3.46411　符合容差

- 仅将起点斜率置零后的几何曲率　2.84050 至 2.84051　超出容差

- 仅将起点斜率置零后的二阶导　3.46410 至 3.46411　符合容差

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.candidate",
  "title": "显式提交零斜率五次式的对照",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ],
      "expression": "D*(10*(s/L)^3-15*(s/L)^4+6*(s/L)^5)"
    }
  },
  "steps": [
    "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)"
  ],
  "note": "这条中间式是根据常用五次曲线构造的对照，未提供实际源码。",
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
      "status": "FAILED",
      "message": "起点斜率实际为 0，边界要求 -0.212556562",
      "witness": {
        "s": "0",
        "actual": "0",
        "expected": "-106278281/500000000"
      }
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
      "message": "终点函数值实际为 -0.6，边界要求 -0.6"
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
      "kind": "peak",
      "title": "全区间峰值",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)",
      "status": "FAILED",
      "message": "几何曲率绝对峰值在 2.84050 至 2.84051 之间，提交值 3.4644，允许绝对误差 0.005",
      "reason": "counterexample",
      "peak": [
        "2.84050",
        "2.84051"
      ],
      "rhs": "8661/2500",
      "tolerance": "1/200",
      "coefficients": [
        "0",
        "0",
        "0",
        "-6",
        "9",
        "-18/5"
      ]
    },
    {
      "level": "L2",
      "kind": "comparison",
      "title": "差异诊断",
      "why": "对照结果仅提示可能的推导来源",
      "required": false,
      "statement": "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)",
      "status": "INFO",
      "message": "符合容差的对照为原曲线的二阶导、仅将起点斜率置零后的二阶导",
      "alternatives": [
        {
          "variant": "原曲线的二阶导",
          "matches": true,
          "interval": [
            "3.46410",
            "3.46411"
          ]
        },
        {
          "variant": "仅将起点斜率置零后的几何曲率",
          "matches": false,
          "interval": [
            "2.84050",
            "2.84051"
          ]
        },
        {
          "variant": "仅将起点斜率置零后的二阶导",
          "matches": true,
          "interval": [
            "3.46410",
            "3.46411"
          ]
        }
      ]
    }
  ]
}
~~~

</details>


## Curve.correct　保留初始斜率的曲线与近似峰值

**VERIFIED**　1 步及相关运算条件全部通过

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · VERIFIED**　f 起点斜率

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**全区间峰值 · VERIFIED**　第 1 步

~~~text
approx(peak_abs(curvature(f)),2.56633,0.00001)
~~~

几何曲率绝对峰值在 2.56633 至 2.56634 之间，提交值 2.56633，允许绝对误差 1e-05

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.correct",
  "title": "保留初始斜率的曲线与近似峰值",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ],
      "expression": "D*(10*(s/L)^3-15*(s/L)^4+6*(s/L)^5)+L*m*((s/L)-6*(s/L)^3+8*(s/L)^4-3*(s/L)^5)"
    }
  },
  "steps": [
    "approx(peak_abs(curvature(f)),2.56633,0.00001)"
  ],
  "proved": [
    "approx(peak_abs(curvature(f)),2.56633,0.00001)"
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
      "message": "起点斜率实际为 -0.212556562，边界要求 -0.212556562"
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
      "message": "终点函数值实际为 -0.6，边界要求 -0.6"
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
      "kind": "peak",
      "title": "全区间峰值",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(peak_abs(curvature(f)),2.56633,0.00001)",
      "status": "VERIFIED",
      "message": "几何曲率绝对峰值在 2.56633 至 2.56634 之间，提交值 2.56633，允许绝对误差 1e-05",
      "peak": [
        "2.56633",
        "2.56634"
      ],
      "rhs": "256633/100000",
      "tolerance": "1/100000",
      "coefficients": [
        "0",
        "-106278281/500000000",
        "0",
        "-1181165157/250000000",
        "456221719/62500000",
        "-1481165157/500000000"
      ]
    }
  ]
}
~~~

</details>


## Curve.identify　直接比较曲率绝对峰值与二阶导绝对峰值

**FAILED**　左侧峰值区间 ['2.56633', '2.56634']，右侧峰值区间 ['3.06565', '3.06566']，允许绝对误差 0

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · VERIFIED**　f 起点斜率

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**全区间峰值 · FAILED**　第 1 步

~~~text
peak_abs(curvature(f))=peak_abs(derivative(f,2))
~~~

左侧峰值区间 ['2.56633', '2.56634']，右侧峰值区间 ['3.06565', '3.06566']，允许绝对误差 0

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.identify",
  "title": "直接比较曲率绝对峰值与二阶导绝对峰值",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ]
    }
  },
  "steps": [
    "peak_abs(curvature(f))=peak_abs(derivative(f,2))"
  ],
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
      "message": "起点斜率实际为 -0.212556562，边界要求 -0.212556562"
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
      "message": "终点函数值实际为 -0.6，边界要求 -0.6"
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
      "kind": "peak",
      "title": "全区间峰值",
      "why": "第 1 步",
      "required": true,
      "statement": "peak_abs(curvature(f))=peak_abs(derivative(f,2))",
      "status": "FAILED",
      "message": "左侧峰值区间 ['2.56633', '2.56634']，右侧峰值区间 ['3.06565', '3.06566']，允许绝对误差 0",
      "sides": [
        [
          "2.56633",
          "2.56634"
        ],
        [
          "3.06565",
          "3.06566"
        ]
      ]
    }
  ]
}
~~~

</details>


## Curve.incomplete　仅提供位移、初始斜率和五次条件

**UNKNOWN**　次数上限 5 需要 6 个独立边界值，目前有 3 个，未补零

**前提可满足性 · VERIFIED**　前提存在可行输入

**输入 · UNKNOWN**　加载数学表达式

~~~text
曲线边界
~~~

次数上限 5 需要 6 个独立边界值，目前有 3 个，未补零

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.incomplete",
  "title": "仅提供位移、初始斜率和五次条件",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m"
      ],
      "end": [
        "D"
      ]
    }
  },
  "steps": [
    "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)"
  ],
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
      "why": "加载数学表达式",
      "required": true,
      "statement": "曲线边界",
      "status": "UNKNOWN",
      "message": "次数上限 5 需要 6 个独立边界值，目前有 3 个，未补零"
    }
  ]
}
~~~

</details>


## Curve.original　只提交完整边界与原估算式

**FAILED**　几何曲率绝对峰值在 2.56633 至 2.56634 之间，提交值 3.4644，允许绝对误差 0.005

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · VERIFIED**　f 起点斜率

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**全区间峰值 · FAILED**　第 1 步

~~~text
approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)
~~~

几何曲率绝对峰值在 2.56633 至 2.56634 之间，提交值 3.4644，允许绝对误差 0.005

**差异诊断 · INFO**　对照结果仅提示可能的推导来源

符合容差的对照为仅将起点斜率置零后的二阶导

- 原曲线的二阶导　3.06565 至 3.06566　超出容差

- 仅将起点斜率置零后的几何曲率　2.84050 至 2.84051　超出容差

- 仅将起点斜率置零后的二阶导　3.46410 至 3.46411　符合容差

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.original",
  "title": "只提交完整边界与原估算式",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ]
    }
  },
  "steps": [
    "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)"
  ],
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
      "message": "起点斜率实际为 -0.212556562，边界要求 -0.212556562"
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
      "message": "终点函数值实际为 -0.6，边界要求 -0.6"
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
      "kind": "peak",
      "title": "全区间峰值",
      "why": "第 1 步",
      "required": true,
      "statement": "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)",
      "status": "FAILED",
      "message": "几何曲率绝对峰值在 2.56633 至 2.56634 之间，提交值 3.4644，允许绝对误差 0.005",
      "reason": "counterexample",
      "peak": [
        "2.56633",
        "2.56634"
      ],
      "rhs": "8661/2500",
      "tolerance": "1/200",
      "coefficients": [
        "0",
        "-106278281/500000000",
        "0",
        "-1181165157/250000000",
        "456221719/62500000",
        "-1481165157/500000000"
      ]
    },
    {
      "level": "L2",
      "kind": "comparison",
      "title": "差异诊断",
      "why": "对照结果仅提示可能的推导来源",
      "required": false,
      "statement": "approx(peak_abs(curvature(f)),5.774*abs(D)/L^2,0.005)",
      "status": "INFO",
      "message": "符合容差的对照为仅将起点斜率置零后的二阶导",
      "alternatives": [
        {
          "variant": "原曲线的二阶导",
          "matches": false,
          "interval": [
            "3.06565",
            "3.06566"
          ]
        },
        {
          "variant": "仅将起点斜率置零后的几何曲率",
          "matches": false,
          "interval": [
            "2.84050",
            "2.84051"
          ]
        },
        {
          "variant": "仅将起点斜率置零后的二阶导",
          "matches": true,
          "interval": [
            "3.46410",
            "3.46411"
          ]
        }
      ]
    }
  ]
}
~~~

</details>


## Curve.substitution　数值代入不足以证明曲线峰值

**UNKNOWN**　未核验曲线 f 的目标量，不能只提交数值代入

**前提可满足性 · VERIFIED**　前提存在可行输入

**曲线边界 · VERIFIED**　f 起点函数值

**曲线边界 · VERIFIED**　f 起点斜率

**曲线边界 · VERIFIED**　f 起点二阶导

**曲线边界 · VERIFIED**　f 终点函数值

**曲线边界 · VERIFIED**　f 终点斜率

**曲线边界 · VERIFIED**　f 终点二阶导

**数学关系 · VERIFIED**　第 1 步

~~~text
approx(5.774*abs(D)/L^2,3.46,0.005)
~~~

**输入 · UNKNOWN**　曲线未用于待证关系

~~~text
曲线定义
~~~

未核验曲线 f 的目标量，不能只提交数值代入

<details><summary>形式化输入及验证记录</summary>

~~~json
{
  "format": "mathci/2",
  "id": "Curve.substitution",
  "title": "数值代入不足以证明曲线峰值",
  "vars": [],
  "assume": [],
  "let": {
    "L": "1",
    "D": "-0.60",
    "m": "-0.212556562"
  },
  "curves": {
    "f": {
      "arg": "s",
      "degree": 5,
      "interval": [
        "0",
        "L"
      ],
      "start": [
        "0",
        "m",
        "0"
      ],
      "end": [
        "D",
        "0",
        "0"
      ]
    }
  },
  "steps": [
    "approx(5.774*abs(D)/L^2,3.46,0.005)"
  ],
  "proved": [
    "approx(5.774*abs(D)/L^2,3.46,0.005)"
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
      "message": "起点斜率实际为 -0.212556562，边界要求 -0.212556562"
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
      "message": "终点函数值实际为 -0.6，边界要求 -0.6"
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
      "statement": "approx(5.774*abs(D)/L^2,3.46,0.005)",
      "status": "VERIFIED",
      "message": "不存在违反该条件的输入"
    },
    {
      "level": "L1",
      "kind": "input",
      "title": "输入",
      "why": "曲线未用于待证关系",
      "required": true,
      "statement": "曲线定义",
      "status": "UNKNOWN",
      "message": "未核验曲线 f 的目标量，不能只提交数值代入"
    }
  ]
}
~~~

</details>
