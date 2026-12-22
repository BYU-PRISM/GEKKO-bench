"""palmer8a

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least squares problem with bounds arising from chemical kinetics
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    0.0740096979553, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       palmer8a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(4)]
    x += [m.Var(1, lb=1e-05) for _ in range(2)]
    m.Minimize((4.757534 - x[0] - x[4]/x[5])**2
        + (3.121416 - x[0] - 0.030461768089*x[1] - 0.0009279193151080186*x[2] - 2.8266062982124175e-05*x[3]
        - x[4]/(x[5] + 0.030461768089))**2
        + (1.207606 - x[0] - 0.09869587728100002*x[1] - 0.009740876192266216*x[2] - 0.0009613843212813211*x[3]
        - x[4]/(x[5] + 0.09869587728100002))**2
        + (0.131916 - x[0] - 0.190385614224*x[1] - 0.03624668210344975*x[2] - 0.006900846835847349*x[3]
        - x[4]/(x[5] + 0.190385614224))**2
        + (-x[0] - 0.26471436601599996*x[1] - 0.0700736955752528*x[2] - 0.018549513898601225*x[3]
        - x[4]/(x[5] + 0.26471436601599996))**2
        + (0.258514 - x[0] - 0.373156048225*x[1] - 0.1392454363268985*x[2] - 0.0519602767531113*x[3]
        - x[4]/(x[5] + 0.373156048225))**2
        + (3.380161 - x[0] - 0.6168500184040001*x[1] - 0.3805039452050153*x[2] - 0.23471386560250834*x[3]
        - x[4]/(x[5] + 0.6168500184040001))**2
        + (10.762813 - x[0] - 0.9214675247609999*x[1] - 0.849102399189164*x[2] - 0.7824202860494653*x[3]
        - x[4]/(x[5] + 0.9214675247609999))**2
        + (23.745996 - x[0] - 1.2870085672959999*x[1] - 1.6563910522933023*x[2] - 2.1317894750939166*x[3]
        - x[4]/(x[5] + 1.2870085672959999))**2
        + (44.471864 - x[0] - 1.7134731460089998*x[1] - 2.935990222093979*x[2] - 5.0307404025030324*x[3]
        - x[4]/(x[5] + 1.7134731460089998))**2
        + (76.541947 - x[0] - 2.2008612609*x[1] - 4.843790289730338*x[2] - 10.660510404591088*x[3]
        - x[4]/(x[5] + 2.2008612609))**2
        + (97.874528 - x[0] - 2.4674000736160004*x[1] - 6.088063123280245*x[2] - 15.021687398560534*x[3]
        - x[4]/(x[5] + 2.4674000736160004))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
