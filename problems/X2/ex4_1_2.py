"""ex4_1_2

Set:          X2, MINLPLib
Application:  univariate polynomial with several minima
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; bounds only
Reference:    -663.5000966, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex4_1_2.nl
Also in:      N5/ex4_1_2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.0911, lb=1, ub=2))
    m.Minimize(2.5*x[0]**2 - 500*x[0] + 1.666666666*x[0]**3 + 1.25*x[0]**4 + x[0]**5 + 0.8333333*x[0]**6
        + 0.714285714*x[0]**7 + 0.625*x[0]**8 + 0.555555555*x[0]**9 + x[0]**10 - 43.6363636*x[0]**11
        + 0.41666666*x[0]**12 + 0.384615384*x[0]**13 + 0.357142857*x[0]**14 + 0.3333333*x[0]**15
        + 0.3125*x[0]**16 + 0.294117647*x[0]**17 + 0.277777777*x[0]**18 + 0.263157894*x[0]**19
        + 0.25*x[0]**20 + 0.238095238*x[0]**21 + 0.227272727*x[0]**22 + 0.217391304*x[0]**23
        + 0.208333333*x[0]**24 + 0.2*x[0]**25 + 0.192307692*x[0]**26 + 0.185185185*x[0]**27
        + 0.178571428*x[0]**28 + 0.344827586*x[0]**29 + 0.6666666*x[0]**30 - 15.48387097*x[0]**31
        + 0.15625*x[0]**32 + 0.1515151*x[0]**33 + 0.14705882*x[0]**34 + 0.14285712*x[0]**35
        + 0.138888888*x[0]**36 + 0.135135135*x[0]**37 + 0.131578947*x[0]**38 + 0.128205128*x[0]**39
        + 0.125*x[0]**40 + 0.121951219*x[0]**41 + 0.119047619*x[0]**42 + 0.116279069*x[0]**43
        + 0.113636363*x[0]**44 + 0.1111111*x[0]**45 + 0.108695652*x[0]**46 + 0.106382978*x[0]**47
        + 0.208333333*x[0]**48 + 0.408163265*x[0]**49 + 0.8*x[0]**50)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
