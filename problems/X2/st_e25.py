"""st_e25

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  12 variables (0 integer), 8 equations, 8 slacks
Model:        4 variables, 8 constraints (0 equalities), 32 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    0.8901935907, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e25.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(0.488509*x[0] + 0.063565*x[1] + 0.945686*x[2] + 0.210704*x[3] <= 3.562809)
    m.Equation(0.099562*x[3] - 0.324014*x[0] - 0.501754*x[1] - 0.719204*x[2] <= -0.052215)
    m.Equation(0.445225*x[0] - 0.346896*x[1] + 0.637939*x[2] - 0.257623*x[3] <= 0.42792)
    m.Equation(0.647361*x[1] - 0.202821*x[0] + 0.920135*x[2] + 0.983091*x[3] <= 0.84095)
    m.Equation(-(0.88642*x[0]) - 0.802444*x[1] - 0.305441*x[2] - 0.180123*x[3] <= -1.353686)
    m.Equation(0.897498*x[2] - 0.515399*x[0] - 0.42482*x[1] + 0.187268*x[3] <= 2.137251)
    m.Equation(0.060581*x[1] - 0.591515*x[0] - 0.427365*x[2] + 0.579388*x[3] <= -0.290987)
    m.Equation(0.423524*x[0] + 0.940496*x[1] - 0.437944*x[2] - 0.742941*x[3] <= 0.37362)
    m.Minimize((0.813396*x[0] + 0.67444*x[1] + 0.305038*x[2] + 0.129742*x[3] + 0.217796)*(0.224508*x[0] + 0.063458*x[1] + 0.93223*x[2] + 0.528736*x[3] + 0.091947))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
