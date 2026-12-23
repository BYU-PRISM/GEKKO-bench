"""himmelbf

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  4 variables data fitting problems by Himmelblau
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: division
Reference:    318.571748791, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       himmelbf.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.7))
    x.append(m.Var(90))
    x.append(m.Var(1500))
    x.append(m.Var(10))
    m.Minimize(10000*(x[0]**2/7.391 - 1)**2
        + 10000*((x[0]**2 + 0.000428*x[1]**2 + 1.83184e-07*x[2]**2)/(11.18*(0.000428*x[3]**2 + 1)) - 1)**2
        + 10000*((x[0]**2 + 0.001*x[1]**2 + 1e-06*x[2]**2)/(16.44*(0.001*x[3]**2 + 1)) - 1)**2
        + 10000*((x[0]**2 + 0.00161*x[1]**2 + 2.5921e-06*x[2]**2)/(16.2*(0.00161*x[3]**2 + 1)) - 1)**2
        + 10000*((x[0]**2 + 0.00209*x[1]**2 + 4.3681e-06*x[2]**2)/(22.2*(0.00209*x[3]**2 + 1)) - 1)**2
        + 10000*((x[0]**2 + 0.00348*x[1]**2 + 1.21104e-05*x[2]**2)/(24.02*(0.00348*x[3]**2 + 1)) - 1)**2
        + 10000*((x[0]**2 + 0.00525*x[1]**2 + 2.7562500000000002e-05*x[2]**2)/(31.32*(0.00525*x[3]**2 + 1)) - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
