# MathCI · 数学推导验证

[曲线推导规范与借道算例](agent/输入规范.md#曲线与峰值) · [原始估算、显式多项式与修正对照](Nudge/curves/report.md)


## 快速开始

Windows PowerShell，Python 3.13。首次运行先验证基础推导并建立本地索引。

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.\mathci.cmd check
.venv/Scripts/python.exe -X utf8 -m unittest discover
.\mathci.cmd --strict review agent/example.json
```

最后一条命令预期返回反例。严格入口检查明确写出的关系，不能验证未形式化的物理假设。公开版保留数学算例，未附带现场记录和外部项目文档。

## 历史工具和资料

- [57 种性质自动选择验收](automatic/coverage/report.md)
**提交数学推导**　[自动选择 L1、L2 检查项的用法](automatic/README.md) · [11 份样例的验证报告](automatic/demo/report.md)。直接运行 `.\mathci.cmd review .\automatic\inputs\AGV.estimate.md`，无需指定性质名。用 `submit` 保存并重验依赖。

- [57 种数学性质](properties/README.md)



- [AGV 与 SLAM 基础推导索引](library/基础推导索引.md) 按用途列出首批 51 条基础推导、适用条件和引用示例。

## 交给 Agent 的工作约定

> 请按 agent/输入规范.md 交付 mathci/2 JSON。用 list 和 show 读取已有定义、适用条件和单位。用 vars 声明未知量，assume 只写真实前提，let 定义计算，steps 写每一步待证关系。不能形式化的结论用 unresolved 记录。无需指定性质或测试项。先用 .\mathci.cmd --strict review 文件.json，再用 .\mathci.cmd --strict submit 文件.json。核对反例与发布版本。不得为通过而改写命题、删去失败步骤或擅自缩小适用域。只引用已发布的版本，说明其条件。

```powershell
.\mathci.cmd list
.\mathci.cmd list 刚体
.\mathci.cmd list 雅可比
.\mathci.cmd show SLAM.reprojection
.\mathci.cmd graph
.\mathci.cmd status
.\mathci.cmd check
```

## 兼容原 JSON 格式的提交示例

把下例保存成当前目录的 lateral.json，随后执行下方命令。示例直接给出 a、w、vy 等定义。该例检查在非零角速度下能否从车体横向速度反求后轴偏移。

```json
{
  "id": "Demo.offset",
  "title": "由横向速度反求偏移",
  "vars": ["a", "w"],
  "let": {"vy": "a*w", "estimate": "vy/w"},
  "assume": ["w != 0"],
  "claims": ["estimate == a"],
  "note": "a 单位 m，w 单位 rad/s，vy 单位 m/s。沿用无侧滑和参考点位于纵轴的前提。"
}
```

```powershell
.\mathci.cmd submit .\lateral.json
.\mathci.cmd show Demo.offset
.\mathci.cmd history Demo.offset
.\mathci.cmd show Demo.offset --version 1
.\mathci.cmd restore Demo.offset --version 1
```

submit 自动写入草稿并核验受影响的链条。去掉 w != 0，再按原编号提交，工具会给出 w=0 的反例，show 默认仍读最后发布的版本。restore 将旧输入作为当前草稿重新核验。手动更改 library/drafts 下同名 JSON 时，下次 status 会标记 STALE，运行 check 才执行核验。没有后台文件监听。不要删除已有编号或并发写同一库。

`--lib 目录` 和 `--json` 放在子命令前。check --force 强制全库重验并记录新版本。check、status、submit 和 restore 返回 0 代表当前库全部通过且发布，1 代表至少一项未通过、未发布或待验证，2 代表输入或运行错误。检索命令成功返回 0。Nav2 核验库有已知反例，返回 1 符合预期。开发环境中可用 `.\.venv\Scripts\python.exe mathci.py` 替代启动器。

## 如何建模和判断证据

- vars 是实数变量名列表。let 按 JSON 书写顺序给出定义。assume 是前提，claims 是按顺序逐项证明的条件结论。旧格式的一组 claims 在第一个失败处停止。Markdown 或 derivation 中的各行结论独立求解，不把前一行的结论当作已知。uses 按依赖关系展开上游变量、定义、假设，复用同名量，不重新声明。不同模型同名变量请主动改名。
- 只接收白名单语法。十进制与分数按精确有理数处理，支持 +、-、*、/、**（1 至 16 次整幂）、比较、and/or/not、abs、min、max、clip 及有理函数 diff(表达式,变量)。分母要在整个声明域内非零，不依靠逻辑短路保护。使用 diff 时注明是独立偏导还是总导数，工具对展开后的表达式作偏导。
- 代数检查先确认前提有解，再查定义域，最后用 Z3 对每个结论的否定找解。无解才标 VERIFIED。存在反例、定义域不完整或前提矛盾标 FAILED。带 ? 的代数数为十进制截断显示。语法不支持、直接照抄前提、超时等标 UNKNOWN。BLOCKED 表示上游未通过或缺失。无效 JSON、循环依赖、伪造状态字段拒绝提交。验证器不会判断文字说明、单位、物理假设或符号含义是否合理。
- 可选 source 记录 file、从 1 开始的 lines 数组和逐行拼接的 quote。相对路径以库目录为准。原文变化触发 UNKNOWN 和下游阻塞，需 Agent 对照新原文重新转写。没有绑定的段落不会自动扫描。标题、条件、引用版本、求解器或引擎改动会触发更新。记录文件保留历史输入、父版本和结果，属于本机文件，不提供防篡改保证。
- 两项专用扩展只做证伪。ess_vs_variance 在固定温度下枚举双代价分布，覆盖所有低代价人数和 1 至 8 个 λ ln(2) 档位。区分 depends_only、nonincreasing。no_flow 接受单变量自治有理微分方程，寻找包含初值、分母不为零、满足 allowed 且两端向内的闭区间。工具用区间不变性和常微分方程存在定理反驳无连续前向解。都没有找到反例时返回 UNKNOWN。
- 当前没有通用 Markdown 或 LaTeX 语义解析、自动的代码语义提取、实车数据验证和任意定理证明。证据对录入的形式命题有效，无法识别所有循环论证。引擎在本地按串行文件运行，只处理可信来源的库。

## 开发与回归测试

修改验证器源码会改变版本指纹，包括只调整格式的修改。先运行 `check` 重验推导库，再运行依赖已发布推导的测试。其他推导库可用 `--lib 目录 check` 分别重验。

```powershell
$files = git ls-files '*.py'
uvx ruff@0.17.8 check $files
uvx ruff@0.17.8 format --check $files
.\mathci.cmd check
.venv/Scripts/python.exe -X utf8 -m unittest discover
```

## 许可证

[Zero-Clause BSD (0BSD)](LICENSE)
