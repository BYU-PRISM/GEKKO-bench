"""nonmsqrt

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The "non-matrix square root problem" obtained from an error in writing a correct matrix square
              root problem B by Nocedal and Liu
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 0 equations, 0 slacks
Model:        9 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    0.7518050868, best known (Gekko with IPOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       nonmsqrt.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.16829419696157932))
    x.append(m.Var(-0.15136049906158566))
    x.append(m.Var(0.08242369704835133))
    x.append(m.Var(-0.057580663333013066))
    x.append(m.Var(-0.026470350019554608))
    x.append(m.Var(-0.19835577068862317))
    x.append(m.Var(0.7630021222075776))
    x.append(m.Var(0.18400520763935815))
    x.append(m.Var(-0.12597759885489077))
    m.Minimize((x[0]*x[0] + x[1]*x[0] + x[2]*x[0] - 0.9259593667331212)**2
        + (x[0]*x[1] + x[1]*x[1] + x[2]*x[1] + 0.15750346905483392)**2
        + (x[0]*x[2] + x[1]*x[2] + x[2]*x[2] - 0.8377779726409494)**2
        + (x[3]*x[3] + x[4]*x[3] + x[5]*x[3] + 0.20415777958403747)**2
        + (x[3]*x[4] + x[4]*x[4] + x[5]*x[4] + 0.677059435087132)**2
        + (x[3]*x[5] + x[4]*x[5] + x[5]*x[5] - 0.6373229809621763)**2
        + (x[6]*x[6] + x[7]*x[6] + x[8]*x[6] + 0.2648785478150761)**2
        + (x[6]*x[7] + x[7]*x[7] + x[8]*x[7] + 0.7012804121709144)**2
        + (x[6]*x[8] + x[7]*x[8] + x[8]*x[8] + 0.5157034839695309)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
