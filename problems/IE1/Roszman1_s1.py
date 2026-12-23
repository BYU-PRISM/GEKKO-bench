"""Roszman1_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Roszman1, start 1
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: trigonometric division
Reference:    0.00049484847331, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Roszman1_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.1))
    x.append(m.Var(-1e-05))
    x.append(m.Var(1000))
    x.append(m.Var(-100))
    m.Minimize((0.3183098861837907*m.atan(x[2]/(-x[3] - 4868.68)) - x[0] - 4868.68*x[1] + 0.252429)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 4868.09)) - x[0] - 4868.09*x[1] + 0.252141)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 4867.41)) - x[0] - 4867.41*x[1] + 0.251809)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 3375.19)) - x[0] - 3375.19*x[1] + 0.297989)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 3373.14)) - x[0] - 3373.14*x[1] + 0.296257)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 3372.03)) - x[0] - 3372.03*x[1] + 0.295319)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 2473.74)) - x[0] - 2473.74*x[1] + 0.339603)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 2472.35)) - x[0] - 2472.35*x[1] + 0.337731)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 2469.45)) - x[0] - 2469.45*x[1] + 0.33382)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1894.65)) - x[0] - 1894.65*x[1] + 0.38951)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1893.4)) - x[0] - 1893.4*x[1] + 0.386998)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1497.24)) - x[0] - 1497.24*x[1] + 0.438864)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1495.85)) - x[0] - 1495.85*x[1] + 0.434887)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1493.41)) - x[0] - 1493.41*x[1] + 0.427893)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1208.68)) - x[0] - 1208.68*x[1] + 0.471568)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1206.18)) - x[0] - 1206.18*x[1] + 0.461699)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 1206.04)) - x[0] - 1206.04*x[1] + 0.461144)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 997.92)) - x[0] - 997.92*x[1] + 0.513532)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 996.61)) - x[0] - 996.61*x[1] + 0.506641)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 996.31)) - x[0] - 996.31*x[1] + 0.505062)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 834.94)) - x[0] - 834.94*x[1] + 0.535648)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 834.66)) - x[0] - 834.66*x[1] + 0.533726)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 710.03)) - x[0] - 710.03*x[1] + 0.568064)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 530.16)) - x[0] - 530.16*x[1] + 0.612886)**2
        + (0.3183098861837907*m.atan(x[2]/(-x[3] - 464.17)) - x[0] - 464.17*x[1] + 0.624169)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
