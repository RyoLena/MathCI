"""Turn derivation statements into independent MathCI obligations without a property list."""

import ast
import hashlib
import json
import re

from mathlib_v1 import engine
from mathprops import TITLES, add, evaluate, mul, trans

NAME = r"[A-Za-z][A-Za-z0-9_]*"
SAFE = (
    ValueError,
    TypeError,
    KeyError,
    SyntaxError,
    RecursionError,
    OverflowError,
    IndexError,
    engine.z.Z3Exception,
)
FUNCS = {"diff", "min", "max", "abs", "clip", "cos", "sin"}
FACTS = {
    "正定": "pd",
    "半正定": "psd",
    "可逆": "full_rank",
    "满列秩": "full_rank",
    "正交": "orthogonal",
    "旋转矩阵": "rotation",
    "凸函数": "jensen",
    "单调不减": "nondecreasing",
    "单调递增": "increasing",
    "严格单调递增": "increasing",
    "严格正定": "pd",
    "单射": "injective",
    "可唯一反演": "injective",
    "非负": "nonnegative",
    "单位向量": "unit",
    "单位四元数": "unit",
    "协方差矩阵": "psd",
    "归一化权重": "simplex",
}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def markdown(path):
    """One statement per line. Keep unrecognized prose visible and non-publishable."""
    key = path.stem
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.-]{0,79}", key):
        key = "Doc." + hashlib.sha256(path.stem.encode("utf8")).hexdigest()[:16]
    doc = {"id": key, "title": path.stem, "derivation": []}
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line in (
            "$$",
            r"\[",
            r"\]",
            chr(96) * 3,
            "~~~",
            chr(96) * 3 + "math",
            "~~~math",
        ):
            continue
        if line.startswith("# "):
            doc["title"] = line[2:].strip()
            continue
        if re.fullmatch(r"#+\s*(?:推导|定义|证明|条件|结论|公式|假设)", line):
            continue
        line = re.sub(r"^[-*]\s+|^\d+\.\s+", "", line)
        header = re.fullmatch(
            r"(id|编号|标题|title|uses|引用|vars|变量|assume|假设|已知|前提)\s*[:：]\s*(.+)", line
        )
        if header:
            key, value = header.groups()
            if key in ("id", "编号", "title", "标题"):
                doc["title" if key in ("title", "标题") else "id"] = value.strip()
            elif key in ("uses", "引用", "vars", "变量"):
                doc.setdefault("uses" if key in ("uses", "引用") else "vars", []).extend(
                    re.split("[、，,\\s]+", value.strip())
                )
            else:
                doc.setdefault("assume", []).extend(v.strip() for v in re.split("[；;]", value))
            continue
        doc["derivation"].append(line)
    return doc


def clean(text):
    require(isinstance(text, str) and len(text) <= 8000, "推导行不是短文本")
    text = text.strip().strip("$" + chr(96)).strip().rstrip("。；;")
    text = re.sub(r"^(?:因此|所以|可得|则|定义|令|设)[：:，,\s]*", "", text).strip().strip("$")
    text = text.replace("−", "-").replace("×", "*").replace("·", "*")
    text = (
        text.replace("²", "**2")
        .replace("³", "**3")
        .replace("≤", "<=")
        .replace("≥", ">=")
        .replace("≠", "!=")
    )
    text = (
        text.replace(r"\cdot", "*")
        .replace(r"\times", "*")
        .replace(r"\left", "")
        .replace(r"\right", "")
    )
    text = text.replace(r"\cos", "cos").replace(r"\sin", "sin")
    text = text.replace(r"\leq", "<=").replace(r"\geq", ">=").replace(r"\neq", "!=")
    text = text.replace(r"\,", " ").replace(r"\!", "")
    text = re.sub(r"\^\{?\\(?:top|mathsf\{T\})\}?", " .T", text)
    text = re.sub(r"\^\{([0-9]+)\}", r"**\1", text).replace("^", "**")
    text = re.sub(r"_\{([A-Za-z0-9_]+)\}", r"_\1", text)
    for a, b in zip(
        "αβγδθφψρστωκμελ",
        "alpha beta gamma delta theta phi psi rho sigma tau omega kappa mu eps lam".split(),
    ):
        text = text.replace(a, b)
    text = re.sub(
        r"\\(alpha|beta|gamma|delta|theta|phi|psi|rho|sigma|tau|omega|kappa|mu)(?![a-zA-Z])",
        r"\1",
        text,
    )
    for _ in range(8):
        updated = re.sub(r"\\(?:d|t)?frac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", text)
        if updated == text:
            break
        text = updated

    def matrix(m):
        return "[[" + "],[".join(r.replace("&", ",") for r in m[2].split("\\\\")) + "]]"

    text = re.sub(r"\\begin\{([bp]matrix)\}(.*?)\\end\{\1\}", matrix, text)
    return text.strip()


def flatten(x):
    if isinstance(x, list):
        return [z for v in x for z in flatten(v)]
    return [x]


def shape(x):
    if not isinstance(x, list):
        return ()
    require(
        0 < len(x) <= 12 and all(shape(v) == shape(x[0]) for v in x),
        "数组为空、过大或各行长度不一致",
    )
    dims = (len(x),) + shape(x[0])
    require(len(dims) <= 2, "只支持向量和矩阵")
    return dims


def vector(x):
    require(len(shape(x)) <= 1, "需要标量或向量")
    return flatten(x)


def matrix(x):
    require(len(shape(x)) == 2, "需要矩阵")
    return x


def mapped(x, fn):
    return [mapped(i, fn) for i in x] if isinstance(x, list) else fn(x)


def jac(f, wrt):
    return [[f"diff(({u}),{x})" for x in wrt] for u in vector(f)]


def closed_interval(name, assumptions):
    """Use a closed state interval only when actually present in the premises."""
    for s in assumptions:
        n = expr(s)
        if (
            isinstance(n, ast.Compare)
            and len(n.ops) == 2
            and all(isinstance(op, ast.LtE) for op in n.ops)
            and isinstance(n.comparators[0], ast.Name)
            and n.comparators[0].id == name
        ):
            return (ast.get_source_segment(s, n.left), ast.get_source_segment(s, n.comparators[1]))
    return None


def expr(text):
    t = ast.parse(text, mode="eval").body
    require(sum(1 for _ in ast.walk(t)) <= 1000, "单个表达式过大")
    return t


def substitute(text, bindings):
    return re.sub(
        r"\b[A-Za-z][A-Za-z0-9_]*\b",
        lambda m: "(" + bindings[m[0]] + ")" if m[0] in bindings else m[0],
        text,
    )


def role(name):
    return {
        "Sigma": "P",
        "Cov": "P",
        "covariance": "P",
        "Rotation": "R",
        "rotation": "R",
        "Transform": "T",
        "weights": "weights",
        "probabilities": "weights",
        "jacobian": "J",
        "gradient": "grad",
        "Hessian": "H",
        "hessian": "H",
        "quat": "q",
        "quaternion": "q",
    }.get(name, name)


class Derivation:
    def __init__(self, doc, parents):
        self.doc = doc
        self.parents = parents
        self.base = {
            k: doc.get(k, default) for k, default in [("id", ""), ("title", ""), ("uses", [])]
        }
        self.base.update(vars=list(doc.get("vars", [])), assume=[], let={})
        self.arrays = {}
        self.functions = {}
        self.symbols = set(self.base["vars"])
        for p in parents:
            self.symbols.update(p.get("vars", []))
            self.symbols.update(p.get("let", {}))
            self.arrays.update(p.get("arrays", {}))
        self.defined = {}
        self.guesses = []
        self.gaps = []
        self.assertions = []
        self.facts = []
        self.derived = "derivation" in doc
        self.infer_names = "vars" not in doc and self.derived
        self.active = ""
        self.origin = {}
        self.angles = set().union(*(set(p.get("angles", [])) for p in parents))
        self.guards = {}
        self.checks = []
        self.seen = set()

    def gap(self, why):
        self.gaps.append(dict(statement=self.active, reason=str(why)))

    def name(self, k):
        require(re.fullmatch(NAME, k) and k not in FUNCS, "变量名称不合法 " + k)
        require(k not in self.angles, "角度只允许以 sin 或 cos 形式使用，暂不支持其直接运算或微分")
        if k not in self.symbols:
            require(self.infer_names, "未声明变量 " + k)
            self.base["vars"].append(k)
            self.symbols.add(k)
        return k

    def value(self, node, text):
        def visit(n):
            if isinstance(n, ast.List):
                return [visit(x) for x in n.elts]
            if isinstance(n, ast.Name):
                require(n.id not in self.angles, "角度不能直接作代数变量")
                return self.arrays[n.id] if n.id in self.arrays else self.name(n.id)
            if isinstance(n, ast.Constant) and type(n.value) in (float, int):
                token = ast.get_source_segment(text, n)
                require(re.fullmatch(r"\d*\.?\d+|\d+\.", token), "数字必须是普通十进制")
                return token
            if isinstance(n, ast.Attribute) and n.attr == "T":
                return trans(matrix(visit(n.value)))
            if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
                return mapped(
                    visit(n.operand),
                    lambda x: ("-" if isinstance(n.op, ast.USub) else "+") + "(" + x + ")",
                )
            if isinstance(n, ast.BinOp):
                x, y = visit(n.left), visit(n.right)
                dx, dy = shape(x), shape(y)
                if isinstance(n.op, ast.MatMult) or (dx and dy and isinstance(n.op, ast.Mult)):
                    require(dx and dy, "矩阵相乘需要两个数组")
                    a = [x] if len(dx) == 1 else x
                    b = [[u] for u in y] if len(dy) == 1 else y
                    m = mul(a, b)
                    if len(dy) == 1:
                        m = [r[0] for r in m]
                    return m[0] if len(dx) == 1 else m
                op = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "**"}.get(
                    type(n.op)
                )
                require(op, "不支持的运算")
                if op in ("+", "-") and (dx or dy):
                    require(dx == dy, "加减法维度不一致")
                    return add(x, y, op) if len(dx) == 2 else add([x], [y], op)[0]
                if dy:
                    require(op == "*", "只支持标量乘除数组")
                    return mapped(y, lambda v: f"({x})*({v})")
                if dx:
                    require(op in ("*", "/"), "数组不支持此运算")
                return mapped(x, lambda v: f"({v}){op}({y})")
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
                fn = n.func.id
                if fn in ("sin", "cos"):
                    require(
                        len(n.args) == 1 and isinstance(n.args[0], ast.Name), "仅支持独立角度符号"
                    )
                    angle = n.args[0].id
                    c, s = "cosOf_" + angle, "sinOf_" + angle
                    if angle not in self.angles:
                        require(
                            angle not in self.base["let"]
                            and angle not in self.arrays
                            and not any(angle in p.get("let", {}) for p in self.parents)
                            and angle not in {x for p in self.functions.values() for x in p},
                            "只允许独立角度",
                        )
                        require(all(k not in self.symbols for k in (c, s)), "三角辅助变量重名")
                        self.angles.add(angle)
                        self.base["vars"].extend([c, s])
                        self.symbols.update([c, s])
                        self.base["assume"].append(f"{c}*{c}+{s}*{s}==1")
                    return c if fn == "cos" else s
                args = [visit(i) for i in n.args]
                if fn in self.functions:
                    params = self.functions[fn]
                    require(
                        len(args) == len(params) and not any(shape(v) for v in args),
                        "函数参数不匹配",
                    )
                    # Function definitions are materialized pointwise. Expand
                    # before substitution, including any intermediate aliases.
                    return mapped(
                        self.defined[fn],
                        lambda u: substitute(self.expand(u), dict(zip(params, args))),
                    )
                require(fn in FUNCS and not any(shape(v) for v in args), "不支持的函数 " + fn)
                return fn + "(" + ",".join(args) + ")"
            raise ValueError("无法解释表达式 " + text[:80])

        result = visit(node)
        shape(result)
        require(all(len(x) <= 12000 for x in flatten(result)), "展开超过求解器限制")
        return result

    def parse(self, text):
        return self.value(expr(text), text)

    def expand(self, s):
        defs = {k: v for d in [*self.parents, self.base] for k, v in d.get("let", {}).items()}
        for _ in range(len(defs) + 1):
            nxt = substitute(s, defs)
            require(len(nxt) <= 10000, "展开式过大")
            if nxt == s:
                return s
            s = nxt
        raise ValueError("定义递归")

    def define(self, k, val, params=None):
        require(
            re.fullmatch(NAME, k)
            and k not in self.symbols
            and k not in self.arrays
            and k not in FUNCS,
            "定义与已有变量冲突 " + k,
        )
        shape(val)
        self.origin[k] = self.active

        def register(key, x):
            require(key not in self.symbols and key not in self.arrays, "分量名称重名 " + key)
            if isinstance(x, list):
                return [register(key + "_" + str(j + 1), v) for j, v in enumerate(x)]
            self.base["let"][key] = x
            self.symbols.add(key)
            return key

        names = register(k, val)
        if shape(val):
            self.arrays[k] = names
        self.defined[k] = val
        if params:
            self.functions[k] = params

    def relation(self, text, assume=False):
        # Explicit premises never come from a conclusion or a numerical example.
        text = re.sub(r"(?<![<>=!])=(?!=)", "==", text)
        n = expr(text)
        if isinstance(n, ast.Compare) and len(n.ops) == 1 and isinstance(n.ops[0], ast.Eq):
            a, b = [self.value(x, text) for x in (n.left, n.comparators[0])]
            require(shape(a) == shape(b), "等式两边维度不一致")
            parts = [f"({x})==({y})" for x, y in zip(flatten(a), flatten(b))]
        else:
            require(isinstance(n, (ast.Compare, ast.BoolOp, ast.UnaryOp)), "缺少可检验关系")
            for term in ast.walk(n):
                if isinstance(term, ast.Name) and term.id not in FUNCS:
                    self.name(term.id)
            parts = [text]
        if assume:
            self.base["assume"].extend(parts)
        else:
            self.assertions.append((self.active, parts))

    def line(self, raw):
        self.active = raw
        s = clean(raw)
        remainder = re.fullmatch(
            r"(.+?)\s*(?<![<>!=])=(?!=)\s*(.+?)\s*\+\s*O\(\s*(" + NAME + r")\*\*(\d+)\s*\)", s
        )
        if remainder:
            left, right, x, n = remainder.groups()
            f = self.parse(left.strip())
            g = self.parse(right.strip())
            require(not shape(f) and not shape(g), "仅支持标量余项")
            self.ask(
                "taylor",
                "从大 O 余项提取阶数，逐项检查零点导数",
                f=[f"({f})-({g})"],
                wrt=[self.name(x)],
                at=0,
                order=int(n),
            )
            return
        m = re.fullmatch(r"(?:假设|已知|前提|assume)[ :：]+(.+)", s)
        if m:
            self.relation(m[1], True)
            return
        m = re.fullmatch(
            r"("
            + NAME
            + r")(?:\([\w,\s]+\))?\s*(?:是|为|满足|具有)?\s*("
            + "|".join(FACTS)
            + r")(?:矩阵)?",
            s,
        )
        if m:
            self.facts.append((m[1], FACTS[m[2]], raw, m[2]))
            return
        bits = re.split(r"(?<![<>!=])=(?!=)", s)
        head = re.fullmatch(r"(" + NAME + r")(?:\(([^()]+)\))?", bits[0].strip())
        if len(bits) > 1 and head and head[1] not in self.symbols | self.arrays.keys() | FUNCS:
            params = [self.name(v.strip()) for v in head[2].split(",")] if head[2] else []
            require(len(set(params)) == len(params), "函数自变量重复")
            rhs = bits[1].strip()
            node = expr(rhs)
            if isinstance(node, (ast.Compare, ast.BoolOp)) and not params and len(bits) == 2:
                require(head[1] not in self.guards, "重复守卫定义")
                for t in ast.walk(node):
                    if isinstance(t, ast.Name) and t.id not in FUNCS:
                        self.name(t.id)
                self.guards[head[1]] = rhs
                return
            body = self.value(node, rhs)
            require(not self.angles.intersection(params), "不支持对三角函数的角度变量求导")
            self.define(head[1], body, params)
            if len(bits) > 2:
                for rhs in bits[2:]:
                    self.relation(head[1] + "==" + rhs)
        else:
            self.relation(s)

    def load(self):
        for k, x in self.doc.get("let", {}).items():
            self.active = f"{k} = {x}"
            if isinstance(x, list):
                require(all(type(v) in (str, int, float) for v in flatten(x)), "数组分量类型不合法")
                self.define(k, mapped(x, lambda v: self.parse(str(v))))
            else:
                require(isinstance(x, str), "标量定义应为字符串")
                # Keep scalar expressions byte-for-byte for existing checkers.
                self.define(k, x)
        for statement in self.doc.get("assume", []):
            self.active = statement
            if self.derived:
                self.relation(clean(statement), True)
            else:
                self.base["assume"].append(statement)
        for raw in self.doc.get("derivation", []):
            try:
                self.line(raw)
            except SAFE as err:
                self.gap(err)
        for text in self.doc.get("claims", []):
            self.active = text
            if self.derived or self.arrays:
                try:
                    self.relation(clean(text))
                except SAFE as err:
                    self.gap(err)
            else:
                self.assertions.append((text, [text]))

    def ask(self, kind, why, required=True, **args):
        signature = (kind, json.dumps(args, sort_keys=True), required)
        if signature in self.seen:
            return
        self.seen.add(signature)
        self.guesses.append((self.active, kind, why, required, args))

    def function_checks(self, k, f, x):
        v = vector(f)
        data = dict(wrt=x, f=v)
        j = jac(v, x)
        # Full rank is a local linear test. Also look for equal observations
        # at two different parameter vectors, without assuming the map linear.
        if k not in ("loss", "cost", "sse", "mse", "L") or len(v) > 1:
            self.ask("full_rank", "参数到输出的雅可比是否处处满列秩", False, A=j)
            self.ask("injective", "同一观测能否由不同参数产生", False, params=x, f=v)
        if len(v) == 1:
            if len(x) == 1:
                self.ask("monotone", "标量函数的一阶导数是否非负", False, **data)
            self.ask("convex", "目标函数的海森矩阵是否半正定", False, **data)
        if k.lower() in ("loss", "sse", "mse", "squared_distance", "distance", "variance"):
            self.ask(
                "nonnegative",
                "平方损失、距离或方差应非负",
                k.lower() != "loss" or "**2" in str(f),
                f=v,
            )
        if k.lower() in ("projection", "project", "pixel") and len(x) == 3:
            self.ask("scale", "三维点的投影是否保留正尺度不变性", False, params=x, f=v)
        if (
            len(x) == 1
            and len(v) == 1
            and (k.lower() in ("step", "update", "next") or "递推" in self.doc["title"])
        ):
            self.ask("contraction", "标量更新是否使状态绝对值严格减小", False, args=[x[0], v[0]])

    def infer(self):
        a = self.defined
        title = self.doc["title"]
        everything = self.symbols | self.arrays.keys()
        from inference import discover

        discover(self)

        def available(*names):
            return set(names) <= everything

        for k, v in a.items():
            self.active = self.origin[k]
            name = role(k)
            dims = shape(v)
            if k in self.functions:
                self.function_checks(k, v, self.functions[k])
            if len(dims) == 2:
                covariance = name in (
                    "P",
                    "Q",
                    "P0",
                    "P_pred",
                    "P_next",
                    "P_post",
                    "P_prior",
                    "P_update",
                    "cov",
                    "covariance",
                ) or k.startswith("Cov_")
                if name == "R" and (
                    "测量噪声" in title
                    or "观测噪声" in title
                    or available("P", "K", "H")
                    or "协方差" in title
                    and "旋转" not in title
                ):
                    covariance = True
                if covariance:
                    self.ask("psd", "协方差矩阵应对称、半正定", A=v)
                    self.ask("pd", "协方差是否额外满足严格正定", False, A=v)
                elif name == "R" or k.startswith("R_") and not k.endswith("_inv"):
                    self.ask("rotation", "旋转矩阵应正交且行列式为 +1", A=v)
                elif name == "T" or k.startswith("T_") and not k.endswith("_inv"):
                    self.ask("rigid", "齐次刚体变换应有正确末行及合法旋转块", A=v)
                elif name in ("skew", "hat", "cross_matrix"):
                    self.ask("skew", "叉乘矩阵应反对称", A=v)
                elif name in ("information", "Omega", "W", "info", "normal"):
                    self.ask("psd", "信息、非负加权或正规矩阵应为对称半正定", A=v)
                if name == "J" and not self.functions:
                    self.ask("full_rank", "雅可比的列是否线性无关", False, A=v)
                if dims[0] == dims[1] and name not in ("J", "T", "R") and not k.endswith("_inv"):
                    if name == "H" or (not covariance and trans(v) == v):
                        self.ask("psd", "方阵是否对称半正定", False, A=v)
                        self.ask("pd", "方阵是否严格正定", False, A=v)
                    self.ask("full_rank", "方阵是否可逆", False, A=v)
                if k.endswith("_inv") and k[:-4] in self.arrays:
                    self.ask(
                        "inverse", "逆矩阵应满足两侧乘积均为单位阵", A=self.arrays[k[:-4]], B=v
                    )
                if name == "P_next" and available("P", "F", "Q") and not available("K", "H"):
                    self.ask(
                        "covariance",
                        "线性预测的协方差传播，假设过程噪声不相关",
                        A=v,
                        P=self.arrays["P"],
                        F=self.arrays["F"],
                        Q=self.arrays["Q"],
                    )
                if name in ("P_post", "P_update") and available("P", "H", "K", "R"):
                    self.ask(
                        "joseph",
                        "线性观测更新，与 Joseph 形式对照",
                        A=v,
                        **{s: self.arrays[s] for s in ("P", "H", "K", "R")},
                    )
            if len(dims) == 1:
                if name == "weights" or name in ("prob", "probs", "softmax"):
                    self.ask("simplex", "归一化概率应非负且总和为 1", f=v)
                elif len(v) > 1:
                    roots = [expr(u) for u in v]
                    if (
                        all(isinstance(t, ast.BinOp) and isinstance(t.op, ast.Div) for t in roots)
                        and len({ast.dump(t.right) for t in roots}) == 1
                    ):
                        self.ask("simplex", "多个分量共用分母，探测是否构成概率向量", False, f=v)
                if name == "q" and dims == (4,):
                    self.ask(
                        "unit",
                        "作为姿态使用的四元数应满足单位模",
                        bool(re.search("单位四元数|姿态|旋转", title)) or k == "quaternion",
                        f=v,
                    )
                if name in ("normal", "unit_normal", "unit_vector"):
                    self.ask("unit", "归一化方向向量的模长", name != "normal", f=v)
            if not dims:
                if name in (
                    "variance",
                    "var",
                    "mse",
                    "sse",
                    "dist2",
                    "distance",
                    "squared_distance",
                    "NIS",
                ):
                    self.ask("nonnegative", "方差、误差平方或距离的非负性", f=[v])
                if name in ("ESS", "ess") and "weights" in self.arrays:
                    self.ask(
                        "ess",
                        "由归一化权重复核有效样本量及上下界",
                        f=self.arrays["weights"],
                        value=k,
                    )
                if (
                    name in ("omega", "w")
                    and available("v", "L", "t")
                    and ("ackermann" in title.lower() or "阿克曼" in title or "单轨" in title)
                ):
                    self.ask("ackermann", "单轨模型，t 表示转角正切", args=["v", k, "L", "t"])
                if k in ("omega", "w", "w_next", "omega_next", "cmd_w"):
                    speed = next((s for s in ("v_next", "cmd_v", "v", "vx") if available(s)), None)
                    radius = next(
                        (s for s in ("Rmin", "R_min", "min_turning_r") if available(s)), None
                    )
                    if speed and radius:
                        self.ask(
                            "curvature",
                            "输出角速度应受速度和最小转弯半径共同限制",
                            args=[speed, k, radius],
                        )
                if k.endswith("_next") and available(k[:-5]):
                    before = k[:-5]
                    if re.search("递推|收缩|稳定", title) or before in ("e", "error"):
                        self.ask("contraction", "检查一步更新是否向零收缩", False, args=[before, k])
                    limit = next(
                        (
                            p
                            for p in (
                                "rate_max",
                                {"v": "ax_max", "w": "az_max", "omega": "az_max"}.get(before, ""),
                            )
                            if available(p)
                        ),
                        None,
                    )
                    if limit and available("dt"):
                        self.ask(
                            "bounded_rate",
                            "比较离散更新与标称双向变化率界，需核实加减速是否相同",
                            limit == "rate_max" or not available(limit.replace("max", "min")),
                            args=[before, k, limit, "dt"],
                        )
                if k.startswith("clip") or "clip(" in v:
                    n = expr(v)
                    if (
                        isinstance(n, ast.Call)
                        and isinstance(n.func, ast.Name)
                        and n.func.id == "clip"
                        and len(n.args) == 3
                    ):
                        lo, hi = [ast.get_source_segment(v, arg) for arg in n.args[1:]]
                        self.ask("range", "从限幅表达式提取输出范围", f=[k], lo=lo, hi=hi)
                if (
                    k == "K"
                    and available("P", "H", "R")
                    and not any(s in self.arrays for s in ("P", "H", "R"))
                ):
                    self.ask(
                        "gain", "标量线性观测的卡尔曼增益，P 为先验方差", args=["P", "H", "R", "K"]
                    )
        for k, v in a.items():
            name = role(k)
            self.active = self.origin[k]
            if name in ("J", "grad", "H") or k.startswith(("J_", "H_", "grad_")):
                if not self.functions and (
                    k
                    in (
                        "J_outer",
                        "J_inner",
                        "J_bc",
                        "J_ab",
                        "J_composed",
                        "J_total",
                        "J_ac",
                        "J_acomp",
                        "H_red",
                        "H_reduced",
                    )
                    or k == "J"
                    and any(
                        t in ("chain", "stationary", "null") and required
                        for _, t, _, required, _ in self.guesses
                    )
                ):
                    continue
                typ = name.split("_")[0]
                target = k.partition("_")[2]
                inputs = [u for u in self.functions if u != k and (not target or u == target)]
                if not target and len(inputs) > 1:
                    preferred = ("r", "residual", "f") if typ == "J" else ("loss", "cost", "L", "f")
                    inputs = [u for u in preferred if u in inputs][:1]
                if len(inputs) == 1:
                    u = inputs[0]
                    x, f = self.functions[u], vector(a[u])
                    if typ == "H" and (len(f) > 1 or u in ("r", "residual")):
                        self.ask(
                            "normal",
                            "残差模型的高斯牛顿近似 JᵀJ，区别于精确二阶导",
                            "高斯牛顿" in title or "Gauss" in title or "J" in a,
                            A=v,
                            J=jac(f, x),
                        )
                    elif typ == "H":
                        self.ask("hessian", "对标量目标自动求二阶导数", A=v, wrt=x, f=f)
                    else:
                        output = v
                        if not shape(v):
                            output = [[v]]
                        elif len(shape(v)) == 1:
                            output = [v] if len(f) == 1 else [[s] for s in v]
                        self.ask(
                            "jacobian",
                            "对 " + u + " 按参数声明顺序逐分量求导并核对",
                            A=output,
                            wrt=x,
                            f=f,
                        )
                elif target:
                    self.gap("未找到 " + k + " 所对应的函数 " + target + "，请确认函数名及参数顺序")
                elif typ == "H" and "J" in self.arrays and not available("K"):
                    self.ask("normal", "线性化残差的正规矩阵", A=v, J=self.arrays["J"])
                elif typ in ("J", "grad") and (
                    self.functions
                    or typ == "grad"
                    or k == "jacobian"
                    or (shape(v) and self.derived)
                ):
                    self.gap(
                        "无法确定导数对应的函数及参数顺序，请使用 f(x,y) 等函数定义，多函数时可写 J_函数名 或 grad_函数名"
                    )
            if name == "forward" and available("left", "right", "track", "omega"):
                self.ask(
                    "diff_drive",
                    "轮速应能从差速运动学反推",
                    args=["left", "right", "track", k, "omega"],
                )
            if k == "refX" and available("refY", "vx", "vy", "a", "b", "w"):
                self.ask(
                    "twist",
                    "任意平面刚体点满足速度平移公式",
                    args=["vx", "vy", "a", "b", "w", "refX", "refY"],
                )
            if (
                k == "u"
                and available("X", "Y", "Z", "fx", "fy", "cx", "cy", "v")
                and not self.functions
            ):
                self.ask(
                    "projection", "无畸变针孔投影与可见深度", args="X Y Z fx fy cx cy u v".split()
                )
            if k == "dx" and available("dy", "dtheta", "v", "w", "a", "c", "s", "dt"):
                self.ask(
                    "euler",
                    "检查步首速度积分和偏移点旋转贡献",
                    "欧拉" in title or "Euler" in title,
                    args="v w a c s dt dx dy dtheta".split(),
                )
            if k == "stop_distance" and available("v", "delay", "decel"):
                self.ask(
                    "brake", "纯延迟与恒定减速下的停车距离下界", args=["v", "delay", "decel", k]
                )
            if k == "r" and available("nx", "ny", "nz", "dx", "dy", "dz") and "点到平面" in title:
                self.ask("plane", "单位法向量下点差的法向投影", args="dx dy dz nx ny nz r".split())
        for k, kind, raw, term in self.facts:
            self.active = raw
            if k not in a:
                self.gap("找不到性质所指的已定义对象 " + k)
                continue
            v = a[k]
            if kind in ("pd", "psd", "orthogonal", "rotation", "full_rank"):
                if term == "可逆" and (len(shape(v)) != 2 or len(v) != len(v[0])):
                    self.gap("逆矩阵要求方阵")
                else:
                    self.ask(kind, "来自推导中的明示结论", A=v)
            elif kind in ("injective", "nondecreasing", "increasing", "jensen"):
                require(k in self.functions, "缺少函数自变量")
                self.ask(
                    kind,
                    "核验 " + k + " 的明示结论「" + term + "」",
                    f=vector(v),
                    params=self.functions[k],
                )
            else:
                self.ask(kind, "来自推导中的明示结论", f=vector(v))

    def property(self, kind, args):
        if kind in ("nondecreasing", "increasing", "jensen"):
            # Check pairs over the entire input domain, not just derivative
            # signs on a connected component.
            params = args["params"]
            require(len(args["f"]) == 1, "需要标量函数")
            require(kind == "jensen" or len(params) == 1, "全局单调性限一元函数")
            source = [*self.parents, self.base]
            renamed = {x: "propTwin" + str(i) for i, x in enumerate(params)}
            inputs = [v for d in source for v in d.get("vars", [])]
            require(not set(inputs) & (set(renamed.values()) | {"propMix"}), "辅助变量重名")
            assumptions = [self.expand(a) for d in source for a in d.get("assume", [])]
            original = self.expand(args["f"][0])
            other = substitute(original, renamed)
            doc = dict(
                vars=inputs + list(renamed.values()),
                assume=assumptions + [substitute(a, renamed) for a in assumptions],
                claims=[],
            )
            if kind == "jensen":
                doc["vars"].append("propMix")
                doc["assume"].append("0<=propMix<=1")
                mid = {p: f"propMix*{p}+(1-propMix)*{q}" for p, q in renamed.items()}
                doc["claims"] = [substitute(a, mid) for a in assumptions if substitute(a, mid) != a]
                doc["claims"].append(
                    f"({substitute(original, mid)})<=propMix*({original})+(1-propMix)*({other})"
                )
            else:
                cmp = "<" if kind == "increasing" else "<="
                doc["claims"] = [f"{params[0]}>=propTwin0 or ({original}){cmp}({other})"]
            return dict(model=doc, proof=engine.verify(doc, []))
        if kind in ("injective", "scale"):
            # Inline all definitions before duplicating parameters, including
            # inherited ones. Identical symbols in other inputs remain shared.
            source = [*self.parents, self.base]
            spec = dict(
                kind=kind,
                vars=[v for p in source for v in p.get("vars", [])],
                assume=[self.expand(a) for p in source for a in p.get("assume", [])],
                params=args["params"],
                f=[self.expand(x) for x in args["f"]],
            )
            return evaluate(spec, {})
        scope = [*self.parents, self.base]
        return evaluate(dict(kind=kind, uses=[self.base["id"]], **args), {self.base["id"]: scope})

    def put(self, level, kind, why, required, statement, result, claims):
        check = dict(
            level=level,
            kind=kind,
            title=TITLES.get(kind, why),
            why=why,
            required=required,
            statement=statement,
            claims=claims,
            **{k: v for k, v in result.items() if k not in ("proved", "assumptions")},
        )
        if result.get("reason") == "counterexample" and kind in (
            "jacobian",
            "hessian",
            "normal",
            "covariance",
            "joseph",
            "equality",
        ):
            try:
                text = result["claim"]
                node = expr(text)
                if (
                    isinstance(node, ast.Compare)
                    and len(node.ops) == 1
                    and isinstance(node.ops[0], ast.Eq)
                ):
                    ctx = engine.Context()
                    for d in [*self.parents, self.base]:
                        ctx.load(d)
                    z = engine.z
                    replace = [
                        (v, z.RealVal(result["witness"][k])) for k, v in ctx.variables.items()
                    ]
                    vals = [
                        str(
                            z.simplify(
                                z.substitute(ctx.parse(ast.get_source_segment(text, u)), *replace)
                            )
                        )
                        for u in (node.left, node.comparators[0])
                    ]
                    if kind == "jacobian":
                        check["detail"] = f"提交分量为 {vals[0]}，独立求导为 {vals[1]}"
                    else:
                        check["detail"] = f"等式左边为 {vals[0]}，右边为 {vals[1]}"
            except SAFE:
                pass
        if kind == "injective" and result.get("reason") == "counterexample":
            names = next(
                args["params"]
                for raw, typ, _, _, args in self.guesses
                if typ == kind and raw == statement
            )
            w = result["witness"]
            check["detail"] = "相同输出下的两组参数　" + "，".join(
                f"{p} 为 {w.get(p)} 和 {w.get('propAux' + str(i))}" for i, p in enumerate(names)
            )
        if not required and result.get("witness"):
            w = result["witness"]
            values = [
                f"{x}={w[x]}"
                for d in [*self.parents, self.base]
                for x in d.get("vars", [])
                if x in w
            ]
            if values:
                check["detail"] = (
                    check.get("detail", result["message"]) + "。反例输入 " + ", ".join(values)
                )
        self.checks.append(check)

    def run(self):
        self.load()
        ctx = engine.Context()
        for p in [*self.parents, self.base]:
            ctx.load(p)
        if ctx.query() is None:
            pre = engine.result("FAILED", "前提矛盾，拒绝空真", reason="inconsistent")
        else:
            pre = ctx.domain_error() or engine.result(
                "VERIFIED", "在给定前提下有可行输入，定义的分母和限幅区间有效"
            )
        if pre.get("reason") == "domain":
            for expression, condition in ctx.guards:
                if pre["message"].endswith("：" + expression):
                    pre["condition"] = str(condition)
                    pre["detail"] = pre["message"] + "。需要满足 " + str(condition)
                    break
        self.put("L1", "domain", "检查输入域和定义是否合法", True, "前提和定义", pre, [])
        proved = []
        if pre["status"] == "VERIFIED":
            groups = self.assertions
            if not self.derived and groups:
                groups = [("原始命题", [c for _, cs in groups for c in cs])]
            for statement, claims in groups:
                r = engine.verify(dict(self.base, claims=claims), self.parents)
                proved.extend(r.get("proved", []))
                self.put("L1", "equality", "检查推导中的数学关系", True, statement, r, claims)
            try:
                self.infer()
            except SAFE as e:
                self.gap(e)
            required = {
                (kind, json.dumps(args, sort_keys=True))
                for _, kind, _, must, args in self.guesses
                if must
            }
            for statement, kind, why, must, args in self.guesses:
                if not must and (kind, json.dumps(args, sort_keys=True)) in required:
                    continue
                try:
                    result = self.property(kind, args)
                except SAFE as e:
                    result = {"proof": engine.result("UNKNOWN", str(e))}
                self.put(
                    "L2",
                    kind,
                    why,
                    must,
                    statement,
                    result["proof"],
                    result.get("model", {}).get("claims", []),
                )
        must = [c for c in self.checks if c["required"]]
        issue = next((c for c in must if c["status"] == "FAILED"), None)
        issue = issue or next((c for c in must if c["status"] == "UNKNOWN"), None)
        if issue:
            summary = {
                k: issue[k]
                for k in ["status", "message", "witness", "reason", "claim"]
                if k in issue
            }
        elif self.gaps:
            summary = engine.result("UNKNOWN", "存在无法解释的推导，未发布")
        elif len(must) == 1:
            summary = engine.result("UNKNOWN", "只有定义或诊断，没有独立可核验的结论")
        else:
            summary = engine.result(
                "VERIFIED", f"{len(must)} 项必检通过，另有 {len(self.checks) - len(must)} 项诊断"
            )
        bindings = dict(
            self.base, arrays=self.arrays, angles=sorted(self.angles), guards=self.guards
        )
        return dict(
            **summary,
            checks=self.checks,
            unresolved=self.gaps,
            proved=proved,
            assumptions=[s for d in [*self.parents, self.base] for s in d.get("assume", [])],
            bindings=bindings,
        )


def verify(doc, parents):
    if any(k in doc for k in ("unsupported", "no_flow", "ess_vs_variance")):
        return engine.verify(doc, parents)
    audit = Derivation(doc, parents)
    try:
        return audit.run()
    except SAFE as err:
        return engine.result(
            "UNKNOWN",
            "无法完整核验 " + str(err),
            checks=audit.checks,
            unresolved=[*audit.gaps, dict(statement=audit.active, reason=str(err))],
        )


def explain(row):
    lines = []
    if row.get("checks"):
        lines += ["| 层级 | 类型 | 触发原因 | 结果 |", "|---|---|---|---|"]
        for c in row["checks"]:
            label = "必检" if c["required"] else "诊断"
            reason = c["why"].replace("|", "/").replace("\n", " ")
            status = c["status"]
            if not c["required"]:
                status = {"VERIFIED": "成立", "FAILED": "不成立", "UNKNOWN": "未判定"}[status]
            lines.append(f"| {c['level']} {label} | {c['title']} | {reason} | {status} |")
        lines += ["", "诊断描述数学性质，不作为发布条件。反例只适用于所列输入域。", ""]
        for c in sorted(row["checks"], key=lambda item: not item["required"]):
            if c["status"] == "VERIFIED":
                continue
            label = "必检" if c["required"] else "诊断"
            lines += [
                "**" + label + " · " + c["title"] + "**　" + c.get("detail", c["message"]),
                "",
            ]
            if c["required"]:
                lines += ["~~~text", c["statement"], str(c.get("witness", "")), "~~~", ""]
    for gap in row.get("unresolved", []):
        lines += ["未能解释　" + gap["reason"], "", "~~~text", gap["statement"], "~~~", ""]
    return lines
