"""growth

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  GROWTH problem in 3 variables Fit the observed growth g(n) from Gaussian Elimination with
              complete pivoting to a function of the form
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: powers
Reference:    1.0040405841, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       growth.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100))
    x += [m.Var(0) for _ in range(2)]
    m.Minimize((x[0]*8**(x[1] + 2.0794415416798357*x[2]) - 8)**2
        + (x[0]*9**(x[1] + 2.1972245773362196*x[2]) - 8.4305)**2
        + (x[0]*10**(x[1] + 2.302585092994046*x[2]) - 9.5294)**2
        + (x[0]*11**(x[1] + 2.3978952727983707*x[2]) - 10.4627)**2
        + (x[0]*12**(x[1] + 2.4849066497880004*x[2]) - 12)**2
        + (x[0]*13**(x[1] + 2.5649493574615367*x[2]) - 13.0205)**2
        + (x[0]*14**(x[1] + 2.6390573296152584*x[2]) - 14.5949)**2
        + (x[0]*15**(x[1] + 2.70805020110221*x[2]) - 16.1078)**2
        + (x[0]*16**(x[1] + 2.772588722239781*x[2]) - 18.0596)**2
        + (x[0]*18**(x[1] + 2.8903717578961645*x[2]) - 20.4569)**2
        + (x[0]*20**(x[1] + 2.995732273553991*x[2]) - 24.25)**2
        + (x[0]*25**(x[1] + 3.2188758248682006*x[2]) - 32.9863)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
