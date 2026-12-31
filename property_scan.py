"""Automatic property discovery. Unstated semantics remain conditional."""

import json
import re

from mathprops import TITLES, evaluate


def detect(text, catalog, normalize, parse):
    lines = text.splitlines()

    def check(n, raw, spec, note):
        res = evaluate(spec, catalog.chains)
        status = {
            "FAILED": "PROPERTY_REVIEW",
            "VERIFIED": "PROPERTY_MATCH",
            "UNKNOWN": "UNRESOLVED",
        }[res["proof"]["status"]]
        return dict(
            line=n,
            kind="property",
            fragment=raw,
            title=TITLES.get(spec.get("kind"), "未识别性质"),
            status=status,
            note=note,
            spec=spec,
            **res,
        )

    # Explicit blocks provide an unambiguous bridge for generated derivations.
    for block in re.finditer(
        r"(?ms)^(?:~~~|" + chr(96) * 3 + r")mathprops\s*\n(.*?)^(?:~~~|" + chr(96) * 3 + r")\s*$",
        text,
    ):
        n = text.count("\n", 0, block.start()) + 1
        try:
            data = json.loads(block[1])
            for spec in data if isinstance(data, list) else [data]:
                if not isinstance(spec, dict):
                    raise ValueError("需要性质对象")
                yield check(n, block[1], spec, "文档显式声明的性质")
        except (ValueError, TypeError, RecursionError) as err:
            yield dict(
                line=n, fragment=block[1], kind="property", status="UNRESOLVED", error=str(err)
            )
    fenced = False
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith((chr(96) * 3, "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        textline = line.replace(chr(96), "").replace("**", "").replace(r"\%", "%")

        def emit(spec, note):
            return check(i, line, spec, note)

        # Matrices must be explicitly supplied; never assume an arbitrary
        # expression is a rotation just because one letter is named R.
        for m in re.finditer(r"\\begin\{([bp]matrix)\}(.*?)\\end\{\1\}", line):
            try:
                rows = [
                    [parse(normalize(x))[0] for x in r.split("&")]
                    for r in m[2].split("\\\\")
                    if r.strip()
                ]
                names = sorted(set(re.findall(r"\b[A-Za-z][A-Za-z0-9_]*", str(rows))))
                conditions = []
                if {"c", "s"} <= set(names) and re.search(r"cos|sin|单位圆", line):
                    conditions = ["c*c+s*s==1"]
                for name, regex in [
                    ("pd", "(?<!半)(?<!非)(?<!不)正定"),
                    ("psd", "半正定|协方差矩阵"),
                    ("rotation", "旋转矩阵"),
                    ("rigid", "齐次刚体变换"),
                    ("skew", "反对称"),
                    ("orthogonal", "正交矩阵"),
                    ("full_rank", "满列秩"),
                    ("symmetric", "(?<!反)对称矩阵"),
                ]:
                    if re.search(regex, line):
                        yield emit(
                            dict(kind=name, A=rows, vars=names, assume=conditions),
                            "按同行矩阵和性质名称检查，未显式录入的变量约束需复核。",
                        )
            except (ValueError, SyntaxError, RecursionError):
                yield dict(
                    line=i,
                    kind="property",
                    fragment=line,
                    status="UNRESOLVED",
                    error="矩阵项未能转写",
                )
        # Scalar functions with local monotonicity/convexity claims.
        for formula in re.findall(r"\$([^$\n]+)\$", line):
            try:
                normalized = normalize(formula)
                match = re.fullmatch(r"[A-Za-z]\(([A-Za-z])\)\s*=\s*(.+)", normalized)
                if not match:
                    continue
                x = match[1]
                f, _, vars_ = parse(match[2])
                if vars_ != {x}:
                    continue
                for term, kind in [
                    ("单调不减|单调递增", "monotone"),
                    ("凸函数|具有凸性", "convex"),
                    ("单射|唯一反解", "injective"),
                ]:
                    if re.search(term, line):
                        key = "params" if kind == "injective" else "wrt"
                        yield emit(
                            dict(kind=kind, f=[f], vars=[x], **{key: [x]}),
                            "按全实数域检查，需核对原文的区间和可微性。",
                        )
            except (SyntaxError, ValueError, RecursionError):
                continue
        # Correlation, sampling weights, and bounded scalar settings.
        if re.search(r"AR\s*\(?1\)?|相关系数", textline, re.I):
            coef = re.search(
                r"(?:α|\\alpha|rho|ρ|相关系数)[^=：:]{0,30}[=：:]\s*([+-]?\d+(?:\.\d+)?)", textline
            )
            if coef:
                yield emit(
                    dict(kind="contraction", vars=["x"], args=["x", coef[1] + "*x"]),
                    "仅检查一阶自回归齐次部分是否严格收缩，不证明噪声方差和轨迹质量。",
                )
        if re.search("基元|分配|权重", textline):
            ratios = re.findall(r"(?<![\d.])(\d+(?:\.\d+)?)\s*%", textline)
            if 1 < len(ratios) <= 8 and re.search("注入|分配|占比", textline):
                yield emit(
                    dict(kind="range", f=["(" + "+".join(ratios) + ")/100"], lo=0, hi=1),
                    "仅当同行百分比占同一批次互斥份额时适用。",
                )
        for key, v in re.findall(
            r"\b([a-z][\w]*(?:_interval_sec|_hz|_radius|_margin_distance|_weight|_dt|_before_collision|_horizon_m|_confirm_sec|_steps))\b\s*(?:[:=：]|\||放开至|设置为|调整至|(?:由|从)\s*[\d.]+\s*s?\s*(?:收至|下调为|放开至))\s*(-?\d+(?:\.\d+)?)",
            textline,
        ):
            if key.endswith(("_weight", "_confirm_sec", "_margin_distance")):
                spec = dict(kind="nonnegative", f=[v])
            else:
                # Positive denominator check without imposing an arbitrary threshold.
                spec = dict(kind="implication", when="1==1", must=f"({v})>0")
            yield emit(spec, key + " 的标称取值检查，特殊禁用值需核实。")
        # Reciprocal frequency / step-duration identities with explicit values.
        step = re.search(
            r"(\d+(?:\.\d+)?)\s*(?:ms|s|秒)\s*[（(]\s*time_steps\s*[:=]\s*(\d+)", textline
        )
        if step:
            dt = step[1] + ("/1000" if "ms" in step[0] else "") + "/" + step[2]
            yield emit(
                dict(kind="domain", f=[dt]), "仅推得隐含模型步长 " + dt + " 秒，需与实际配置核对。"
            )
        # Explicit scalar ratios with real variables, including denominator
        # conditions. Do not reinterpret file paths or dimension labels.
        for match in re.finditer(r"\\(?:d|t)?frac\{([^{}]+)\}\{([^{}]+)\}", line):
            try:
                den, _, names = parse(normalize(match[2]))
                if not names or names & {
                    "m",
                    "s",
                    "mm",
                    "ms",
                    "pi",
                    "rad",
                    "deg",
                    "Hz",
                    "sin",
                    "cos",
                    "tan",
                }:
                    continue
                yield emit(
                    dict(kind="domain", vars=sorted(names), f=[f"1/({den})"]),
                    "按自由实数检查除数。若有明确非零约束，该候选可排除。",
                )
            except (ValueError, SyntaxError, RecursionError):
                continue
