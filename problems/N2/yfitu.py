"""yfitu

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least-squares problem. This problem arises in measuring angles and distances to a
              vibrating beam using a laser-Doppler velocimeter
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric
Reference:    6.66972062506e-13, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       yfitu.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.6))
    x.append(m.Var(-0.6))
    x.append(m.Var(20))
    m.Minimize((x[2]*m.tan(x[0]) - 21.158931)*(x[2]*m.tan(x[0]) - 21.158931)
        + (x[2]*m.tan(0.9375*x[0] + 0.0625*x[1]) - 17.591719)*(x[2]*m.tan(0.9375*x[0] + 0.0625*x[1]) - 17.591719)
        + (x[2]*m.tan(0.875*x[0] + 0.125*x[1]) - 14.046854)*(x[2]*m.tan(0.875*x[0] + 0.125*x[1]) - 14.046854)
        + (x[2]*m.tan(0.8125*x[0] + 0.1875*x[1]) - 10.519732)*(x[2]*m.tan(0.8125*x[0] + 0.1875*x[1]) - 10.519732)
        + (x[2]*m.tan(0.75*x[0] + 0.25*x[1]) - 7.0058392)*(x[2]*m.tan(0.75*x[0] + 0.25*x[1]) - 7.0058392)
        + (x[2]*m.tan(0.6875*x[0] + 0.3125*x[1]) - 3.5007293)*(x[2]*m.tan(0.6875*x[0] + 0.3125*x[1]) - 3.5007293)
        + x[2]*m.tan(0.625*x[0] + 0.375*x[1])*x[2]*m.tan(0.625*x[0] + 0.375*x[1])
        + (x[2]*m.tan(0.5625*x[0] + 0.4375*x[1]) + 3.5007293)*(x[2]*m.tan(0.5625*x[0] + 0.4375*x[1]) + 3.5007293)
        + (x[2]*m.tan(0.5*x[0] + 0.5*x[1]) + 7.0058392)*(x[2]*m.tan(0.5*x[0] + 0.5*x[1]) + 7.0058392)
        + (x[2]*m.tan(0.4375*x[0] + 0.5625*x[1]) + 10.519732)*(x[2]*m.tan(0.4375*x[0] + 0.5625*x[1]) + 10.519732)
        + (x[2]*m.tan(0.375*x[0] + 0.625*x[1]) + 14.046854)*(x[2]*m.tan(0.375*x[0] + 0.625*x[1]) + 14.046854)
        + (x[2]*m.tan(0.3125*x[0] + 0.6875*x[1]) + 17.591719)*(x[2]*m.tan(0.3125*x[0] + 0.6875*x[1]) + 17.591719)
        + (x[2]*m.tan(0.25*x[0] + 0.75*x[1]) + 21.158931)*(x[2]*m.tan(0.25*x[0] + 0.75*x[1]) + 21.158931)
        + (x[2]*m.tan(0.1875*x[0] + 0.8125*x[1]) + 24.753206)*(x[2]*m.tan(0.1875*x[0] + 0.8125*x[1]) + 24.753206)
        + (x[2]*m.tan(0.125*x[0] + 0.875*x[1]) + 28.379405)*(x[2]*m.tan(0.125*x[0] + 0.875*x[1]) + 28.379405)
        + (x[2]*m.tan(0.0625*x[0] + 0.9375*x[1]) + 32.042552)*(x[2]*m.tan(0.0625*x[0] + 0.9375*x[1]) + 32.042552)
        + (x[2]*m.tan(x[1]) + 35.747869)*(x[2]*m.tan(x[1]) + 35.747869))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
