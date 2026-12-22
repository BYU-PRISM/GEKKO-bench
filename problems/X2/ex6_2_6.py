"""ex6_2_6

Set:          X2, MINLPLib
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; functions: log
Reference:    -2.602527073e-06, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex6_2_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.51802, lb=1e-06, ub=1))
    x.append(m.Var(0.0511, lb=1e-06, ub=1))
    x.append(m.Var(0.43088, lb=1e-06, ub=1))
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(m.log(3.9235*x[0] + 6.0909*x[1] + 0.92*x[2])*(26.9071667605344*x[0] + 41.7710875549227*x[1] + 6.30931398488382*x[2])
        + 0.668686155614739*x[0] - 1.14374230885457*x[1] + 2.8906196099828*x[2]
        + 9.58716676053442*(m.log(x[0])*x[0]) + 16.9310875549227*(m.log(x[1])*x[1])
        + 0.309313984883821*(m.log(x[2])*x[2])
        - 9.58716676053442*(m.log(3.9235*x[0] + 6.0909*x[1] + 0.92*x[2])*x[0])
        - 16.9310875549227*(m.log(3.9235*x[0] + 6.0909*x[1] + 0.92*x[2])*x[1])
        - 0.309313984883821*(m.log(3.9235*x[0] + 6.0909*x[1] + 0.92*x[2])*x[2]) + 18.32*(m.log(x[0])*x[0])
        + 25.84*(m.log(x[1])*x[1]) + 7*(m.log(x[2])*x[2])
        - 18.32*(m.log(3.664*x[0] + 5.168*x[1] + 1.4*x[2])*x[0])
        - 25.84*(m.log(3.664*x[0] + 5.168*x[1] + 1.4*x[2])*x[1])
        - 7*(m.log(3.664*x[0] + 5.168*x[1] + 1.4*x[2])*x[2])
        + m.log(4.0643*x[0] + 5.7409*x[1] + 1.6741*x[2])*(4.0643*x[0] + 5.7409*x[1] + 1.6741*x[2])
        + 4.0643*(m.log(x[0])*x[0]) + 5.7409*(m.log(x[1])*x[1]) + 1.6741*(m.log(x[2])*x[2])
        - 4.0643*(m.log(4.0643*x[0] + 3.22644664511275*x[1] + 1.44980651607875*x[2])*x[0])
        - 5.7409*(m.log(5.31147575751424*x[0] + 5.7409*x[1] + 0.00729924451284409*x[2])*x[1])
        - 1.6741*(m.log(2.25846661774355*x[0] + 3.70876916588753*x[1] + 1.6741*x[2])*x[2])
        - 30.9714667605344*(m.log(x[0])*x[0]) - 47.5119875549227*(m.log(x[1])*x[1])
        - 7.98341398488382*(m.log(x[2])*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
