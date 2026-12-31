"""Positive and deliberately broken examples for every property family."""

from mathprops import ROOT, TITLES, dump


def examples():
    cases = []

    def pair(kind, good, bad):
        cases.append(dict(id="Good." + kind, kind=kind, **good))
        cases.append(dict(id="Bad." + kind, kind=kind, **(good | bad)))

    sym = [[2, 1], [1, 2]]
    skew = [[0, 1], [-1, 0]]
    rot = dict(uses=["SE2.rotate"], A=[["c", "-s"], ["s", "c"]])
    pair("symmetric", dict(A=sym), dict(A=skew))
    pair("skew", dict(A=skew), dict(A=sym))
    pair("pd", dict(A=sym), dict(A=[[1, 1], [1, 1]]))
    pair("psd", dict(A=[[1, 1], [1, 1]]), dict(A=[[1, 2], [2, 1]]))
    pair("orthogonal", rot, dict(A=[[1, 1], [0, 1]]))
    pair("rotation", rot, dict(A=[[1, 0], [0, -1]]))
    pair(
        "rigid",
        dict(uses=["SE2.pose"], A=[["c", "-s", "tx"], ["s", "c", "ty"], [0, 0, 1]]),
        dict(A=[[1, 0, 0], [0, 1, 0], [1, 0, 1]]),
    )
    pair("inverse", rot | dict(B=[["c", "s"], ["-s", "c"]]), dict(B=rot["A"]))
    pair("full_rank", dict(A=[[1, 2], [1, 3], [0, 0]]), dict(A=[[1, 2], [2, 4], [3, 6]]))
    pair("null", dict(A=[[1, -1, 0], [0, 1, -1]], z=[1, 1, 1]), dict(z=[1, 0, 0]))
    pair(
        "covariance",
        dict(F=[[1, 1], [0, 1]], P=sym, Q=[[1, 0], [0, 1]], A=[[7, 3], [3, 3]]),
        dict(A=sym),
    )
    pair("joseph", dict(P=[[2]], K=[["1/2"]], H=[[1]], R=[[1]], A=[["3/4"]]), dict(A=[[1]]))
    pair("normal", dict(J=[[1, 1], [1, 0], [0, 1]], A=sym), dict(A=skew))
    pair(
        "jacobian",
        dict(
            uses=["Jac.camera"],
            wrt=["X", "Y", "Z"],
            f=["u", "v"],
            A=[["fx/Z", 0, "-fx*X/Z**2"], [0, "fy/Z", "-fy*Y/Z**2"]],
        ),
        dict(A=[["fx/Z", 0, "fx*X/Z**2"], [0, "fy/Z", "-fy*Y/Z**2"]]),
    )
    pair("hessian", dict(vars=["x", "y"], wrt=["x", "y"], f=["x*x+x*y+y*y"], A=sym), dict(A=skew))
    pair("convex", dict(vars=["x", "y"], wrt=["x", "y"], f=["(x-y)**2"]), dict(f=["x*x-y*y"]))
    pair(
        "taylor",
        dict(vars=["x"], wrt=["x"], f=["1/(1+x)-(1-x+x**2)"], at=0, order=3),
        dict(order=4),
    )
    pair("monotone", dict(vars=["x"], wrt=["x"], f=["x**3"]), dict(f=["x**2"]))
    pair("domain", dict(vars=["v", "w"], assume=["v!=0"], f=["w/v"]), dict(assume=[]))
    pair("range", dict(vars=["v"], f=["clip(v,-1,1)"], lo=-1, hi=1), dict(hi="0.9"))
    pair("nonnegative", dict(uses=["LS.gradient"], f=["loss"]), dict(f=["-loss"]))
    pair(
        "bounded_rate",
        dict(vars=["x", "u"], args=["x", "clip(u,x-0.1,x+0.1)", 1, "0.1"]),
        dict(args=["x", "u", 1, "0.1"]),
    )
    pair("invariant", dict(vars=["x"], state=["x"], lo=-1, hi=1, f=["x/2"]), dict(f=["2*x"]))
    pair("contraction", dict(vars=["x"], args=["x", "-x/2"]), dict(args=["x", "-x"]))
    pair(
        "injective",
        dict(vars=["a", "b", "v", "w"], params=["a", "b"], f=["a*v+b", "a*w+b"], assume=["v!=w"]),
        dict(assume=[]),
    )
    pair("unit", dict(vars=["t"], f=["(1-t*t)/(1+t*t)", "2*t/(1+t*t)"]), dict(f=[1, 0, 1]))
    pair("norm", dict(uses=["SE2.rotate"], f=["rx", "ry"], z=["px", "py"]), dict(f=["rx", "ry+1"]))
    pair("simplex", dict(vars=["p"], assume=["0<=p<=1"], f=["p", "1-p"]), dict(f=["p", "p"]))
    pair("ess", dict(f=["1/4", "3/4"], value="8/5"), dict(value=2))
    pair(
        "twist",
        dict(uses=["AGV.twist"], args=["vx", "vy", "a", "b", "w", "refX", "refY"]),
        dict(args=["vx", "vy", "a", "b", "w", "refX", "vy-a*w"]),
    )
    pair(
        "diff_drive",
        dict(uses=["AGV.diffDrive"], args=["left", "right", "track", "forward", "omega"]),
        dict(args=["right", "left", "track", "forward", "omega"]),
    )
    pair(
        "ackermann",
        dict(uses=["AGV.ackermann"], args=["v", "omega", "L", "t"]),
        dict(args=["v", "-omega", "L", "t"]),
    )
    pair(
        "curvature",
        dict(vars=["v", "w"], args=["v", "clip(w,-abs(v)/2,abs(v)/2)", 2]),
        dict(args=["v", "w", 2]),
    )
    pair(
        "euler",
        dict(
            uses=["SE2.rotate"],
            vars=["v", "w", "a"],
            args=["v", "w", "a", "c", "s", 1, "v*c-a*w*s", "v*s+a*w*c", "w"],
        ),
        dict(args=["v", "w", "a", "c", "s", 1, "v*c", "v*s", "w"]),
    )
    pair(
        "projection",
        dict(uses=["Jac.camera"], args="X Y Z fx fy cx cy u v".split()),
        dict(args="X Y Z fx fy cx cy v u".split()),
    )
    pair(
        "plane",
        dict(uses=["SLAM.plane"], args="Px-qx Py-qy Pz-qz nx ny nz res".split()),
        dict(args="Px-qx Py-qy Pz-qz nx ny nz -res".split()),
    )
    pair(
        "scale",
        dict(vars=["X", "Y", "Z"], params=["X", "Y", "Z"], assume=["Z>0"], f=["X/Z", "Y/Z"]),
        dict(f=["X/Z", "Y"]),
    )
    pair("gain", dict(uses=["KF.gain"], args=["P", "H", "R", "K"]), dict(args=["P", "H", "R", "k"]))
    pair(
        "schur",
        dict(uses=["Graph.schur"], H=[["a"]], D=[["d"]], B=[["b"]], Dinv=[["1/d"]], A=[["S"]]),
        dict(A=[["a"]]),
    )
    pair("stationary", dict(J=[[1], [1]], r=[1, -1]), dict(r=[1, 1]))
    pair(
        "brake",
        dict(
            vars=["v", "t", "a"],
            assume=["v>=0", "t>=0", "a>0"],
            args=["v", "t", "a", "v*t+v*v/(2*a)"],
        ),
        dict(args=["v", "t", "a", "v*v/(2*a)"]),
    )
    pair("distance", dict(f=[3, 4], value=5), dict(value=-5))
    pair(
        "equality", dict(vars=["p", "q"], f=["(p-q)**2"], z=["p*p-2*p*q+q*q"]), dict(z=["p*p+q*q"])
    )
    pair(
        "lyapunov", dict(vars=["x"], args=["x*x", "x*x", "x*x/4"]), dict(args=["x*x", "x*x", "x*x"])
    )
    pair("chain", dict(inner=sym, outer=skew, A=[[1, 2], [-2, -1]]), dict(A=[[-1, 2], [-2, 1]]))
    pair("mse", dict(f=[1, -2, 3], value="14/3"), dict(value=14))
    pair(
        "cross",
        dict(uses=["SO3.cross"], args="a1 a2 a3 b1 b2 b3 cx cy cz".split()),
        dict(args="a1 a2 a3 b1 b2 b3 -cx cy cz".split()),
    )
    pair("coverage", dict(vars=["t"], guards=["t<2", "t>=2"]), dict(guards=["t<2", "t>2"]))
    pair("exclusion", dict(vars=["t"], guards=["t<2", "t>=2"]), dict(guards=["t<=2", "t>=2"]))
    pair(
        "partition",
        dict(vars=["x"], guards=["x<0", "x==0", "x>0"]),
        dict(guards=["x<=0", "x==0", "x>0"]),
    )
    pair("implication", dict(vars=["x"], when="x>2", must="x>0"), dict(must="x>3"))
    pair("dwell", dict(args=["0.1", "0.5", "0.4"]), dict(args=["0.1", "0.49", "0.4"]))
    pair("freshness", dict(args=["0.8", 1, "0.2"]), dict(args=["1.1", 1, "0.2"]))
    pair("periodic", dict(args=[2, "0.1", "0.01", "2.11"]), dict(args=[2, "0.1", "0.01", 2]))
    pair("balance", dict(args=[100, 5, 30, 65]), dict(args=[100, 6, 30, 65]))
    pair(
        "timeout",
        dict(vars=["T", "t"], args=["T", "t"], trigger="T>0 and t>=T"),
        dict(trigger="t>=T"),
    )
    pair("ordered", dict(args=[0, 1, 2]), dict(args=[0, 2, 1]))
    assert {s["kind"] for s in cases} == set(TITLES)
    return cases


if __name__ == "__main__":
    dump(ROOT / "properties/examples.json", examples())
