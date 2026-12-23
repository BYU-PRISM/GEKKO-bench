"""palmer7a

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least squares problem with bounds arising from chemical kinetics
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    27.9285272601, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       palmer7a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(4)]
    x += [m.Var(1, lb=0) for _ in range(2)]
    m.Minimize((4.419446 - x[0] - x[4]/x[5])**2
        + (3.564931 - x[0] - 0.019495419876*x[1] - 0.0003800713961415359*x[2] - 7.40965145063677e-06*x[3]
        - x[4]/(x[5] + 0.019495419876))**2
        + (2.139067 - x[0] - 0.068538716401*x[1] - 0.004697555645896706*x[2] - 0.0003219644341920307*x[3]
        - x[4]/(x[5] + 0.068538716401))**2
        + (0.404686 - x[0] - 0.190385614224*x[1] - 0.03624668210344975*x[2] - 0.006900846835847349*x[3]
        - x[4]/(x[5] + 0.190385614224))**2
        + (-x[0] - 0.319501910025*x[1] - 0.1020814705096232*x[2] - 0.032615224805985325*x[3]
        - x[4]/(x[5] + 0.319501910025))**2
        + (0.035152 - x[0] - 0.263109495364*x[1] - 0.06922660655069875*x[2] - 0.018214177515316527*x[3]
        - x[4]/(x[5] + 0.263109495364))**2
        + (0.146813 - x[0] - 0.373156048225*x[1] - 0.1392454363268985*x[2] - 0.0519602767531113*x[3]
        - x[4]/(x[5] + 0.373156048225))**2
        + (2.718058 - x[0] - 0.6168500184040001*x[1] - 0.3805039452050153*x[2] - 0.23471386560250834*x[3]
        - x[4]/(x[5] + 0.6168500184040001))**2
        + (9.474417 - x[0] - 0.9214675247609999*x[1] - 0.849102399189164*x[2] - 0.7824202860494653*x[3]
        - x[4]/(x[5] + 0.9214675247609999))**2
        + (26.132221 - x[0] - 1.2870085672959999*x[1] - 1.6563910522933023*x[2] - 2.1317894750939166*x[3]
        - x[4]/(x[5] + 1.2870085672959999))**2
        + (41.451561 - x[0] - 1.7134731460089998*x[1] - 2.935990222093979*x[2] - 5.0307404025030324*x[3]
        - x[4]/(x[5] + 1.7134731460089998))**2
        + (72.283164 - x[0] - 2.2008612609*x[1] - 4.843790289730338*x[2] - 10.660510404591088*x[3]
        - x[4]/(x[5] + 2.2008612609))**2
        + (117.630959 - x[0] - 2.749172911969*x[1] - 7.557951699904112*x[2] - 20.77811608334644*x[3]
        - x[4]/(x[5] + 2.749172911969))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
