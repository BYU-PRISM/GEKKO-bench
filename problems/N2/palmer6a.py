"""palmer6a

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least squares problem with bounds arising from chemical kinetics
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    0.0559488389964, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       palmer6a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(4)]
    x += [m.Var(1, lb=1e-05) for _ in range(2)]
    m.Minimize((10.678659 - x[0] - x[4]/x[5])**2
        + (75.414511 - x[0] - 2.4674000736160004*x[1] - 6.088063123280245*x[2] - 15.021687398560534*x[3]
        - x[4]/(x[5] + 2.4674000736160004))**2
        + (41.513459 - x[0] - 1.949550365169*x[1] - 3.8007466263305814*x[2] - 7.40974697327763*x[3]
        - x[4]/(x[5] + 1.949550365169))**2
        + (20.104735 - x[0] - 1.4926241929*x[1] - 2.227926981230376*x[2] - 3.3254577121991233*x[3]
        - x[4]/(x[5] + 1.4926241929))**2
        + (7.432436 - x[0] - 1.0966236512040002*x[1] - 1.2025834323799927*x[2] - 1.3187814344939863*x[3]
        - x[4]/(x[5] + 1.0966236512040002))**2
        + (1.298082 - x[0] - 0.7615442022250001*x[1] - 0.5799495719425118*x[2] - 0.44165723409569047*x[3]
        - x[4]/(x[5] + 0.7615442022250001))**2
        + (0.1713 - x[0] - 0.6168500184040001*x[1] - 0.3805039452050153*x[2] - 0.23471386560250834*x[3]
        - x[4]/(x[5] + 0.6168500184040001))**2
        + (-x[0] - 0.536979718521*x[1] - 0.28834721810289243*x[2] - 0.1548366080132046*x[3]
        - x[4]/(x[5] + 0.536979718521))**2
        + (0.068203 - x[0] - 0.487388289424*x[1] - 0.23754734466765276*x[2] - 0.11577779397478062*x[3]
        - x[4]/(x[5] + 0.487388289424))**2
        + (0.774499 - x[0] - 0.373156048225*x[1] - 0.1392454363268985*x[2] - 0.0519602767531113*x[3]
        - x[4]/(x[5] + 0.373156048225))**2
        + (2.070002 - x[0] - 0.27415591280100005*x[1] - 0.07516146452374954*x[2] - 0.020605959913968536*x[3]
        - x[4]/(x[5] + 0.27415591280100005))**2
        + (5.574556 - x[0] - 0.121847072356*x[1] - 0.014846709041728298*x[2] - 0.0018090280308559472*x[3]
        - x[4]/(x[5] + 0.121847072356))**2
        + (9.026378 - x[0] - 0.030461768089*x[1] - 0.0009279193151080186*x[2] - 2.8266062982124175e-05*x[3]
        - x[4]/(x[5] + 0.030461768089))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
