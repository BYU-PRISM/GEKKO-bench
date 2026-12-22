"""csched008

Set:          M2, MIPLIB 2017 benchmark set
Application:  cumulative scheduling
Type:         MILP, minimize
Solver size:  1,586 variables (1284 integer), 351 equations, 50 slacks
Model:        1,536 variables, 351 constraints (301 equalities), 5,688 linear or quadratic nonzeros
Features:     mixed binary
Reference:    173.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       csched008.mps.gz
Also in:      L4/csched008, M3/csched008, M4/csched008
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=25) for _ in range(23)]
    x.append(m.Var(2, lb=2, ub=21))
    x.append(m.Var(33, lb=33, ub=73))
    x.append(m.Var(25, lb=25, ub=43))
    x.append(m.Var(121, lb=121, ub=135))
    x.append(m.Var(85, lb=85, ub=115))
    x.append(m.Var(113, lb=113, ub=141))
    x.append(m.Var(84, lb=84, ub=102))
    x.append(m.Var(37, lb=37, ub=51))
    x.append(m.Var(98, lb=98, ub=116))
    x.append(m.Var(78, lb=78, ub=106))
    x.append(m.Var(105, lb=105, ub=114))
    x.append(m.Var(59, lb=59, ub=84))
    x.append(m.Var(86, lb=86, ub=113))
    x.append(m.Var(1, lb=1, ub=24))
    x.append(m.Var(126, lb=126, ub=170))
    x.append(m.Var(70, lb=70, ub=118))
    x.append(m.Var(153, lb=153, ub=159))
    x.append(m.Var(102, lb=102, ub=143))
    x.append(m.Var(139, lb=139, ub=157))
    x.append(m.Var(140, lb=140, ub=156))
    x.append(m.Var(123, lb=123, ub=148))
    x.append(m.Var(148, lb=148, ub=166))
    x.append(m.Var(128, lb=128, ub=147))
    x.append(m.Var(130, lb=130, ub=153))
    x.append(m.Var(7, lb=7, ub=26))
    x.append(m.Var(27, lb=27, ub=84))
    x.append(m.Var(61, lb=61, ub=87))
    x.append(m.Var(13, lb=13, ub=45))
    x.append(m.Var(79, lb=79, ub=97))
    x.append(m.Var(27, lb=27, ub=44))
    x.append(m.Var(19, lb=19, ub=37))
    x.append(m.Var(38, lb=38, ub=64))
    x.append(m.Var(63, lb=63, ub=95))
    x.append(m.Var(130, lb=130, ub=178))
    x.append(m.Var(97, lb=97, ub=109))
    x.append(m.Var(14, lb=14, ub=26))
    x.append(m.Var(89, lb=89, ub=96))
    x.append(m.Var(132, lb=132, ub=143))
    x.append(m.Var(18, lb=18, ub=53))
    x.append(m.Var(6, lb=6, ub=32))
    x.append(m.Var(105, lb=105, ub=122))
    x.append(m.Var(97, lb=97, ub=113))
    x.append(m.Var(17, lb=17, ub=46))
    x.append(m.Var(91, lb=91, ub=123))
    x.append(m.Var(46, lb=46, ub=76))
    x.append(m.Var(41, lb=41, ub=66))
    x.append(m.Var(67, lb=67, ub=96))
    x.append(m.Var(111, lb=111, ub=142))
    x.append(m.Var(129, lb=129, ub=174))
    x.append(m.Var(13, lb=13, ub=28))
    m.Equation(x[1] == 0)
    m.Equation(x[3] - x[1] - 2*x[2] == 0)
    m.Equation(x[6] - x[3] - 2*x[4] - 5*x[5] == 0)
    m.Equation(x[9] - x[6] - 2*x[7] - 5*x[8] == 0)
    m.Equation(x[12] - x[9] - 2*x[10] - 5*x[11] == 0)
    m.Equation(x[15] - x[12] - 2*x[13] - 5*x[14] == 0)
    m.Equation(5*x[5] - x[15] - 3*x[16] - 2*x[17] - 5*x[18] + x[19] == 0)
    m.Equation(5*x[8] - x[19] - 3*x[20] - 3*x[21] - 2*x[22] - 5*x[23] + x[24] == 0)
    m.Equation(5*x[11] - x[24] - 3*x[25] - 3*x[26] - 2*x[27] - 5*x[28] + x[29] == 0)
    m.Equation(5*x[14] - x[29] - 3*x[30] - 3*x[31] - 2*x[32] - 5*x[33] + x[34] == 0)
    m.Equation(5*x[18] - x[34] - 3*x[35] - 3*x[36] - 2*x[37] - 5*x[38] + x[39] == 0)
    m.Equation(5*x[23] - x[39] - 3*x[40] - 3*x[41] - 2*x[42] - 5*x[43] + x[44] == 0)
    m.Equation(5*x[28] - x[44] - 3*x[45] - 3*x[46] - 2*x[47] - 5*x[48] + x[49] == 0)
    m.Equation(5*x[33] - x[49] - 5*x[50] - 3*x[51] - 4*x[52] - 3*x[53] - 2*x[54] - 5*x[55] + x[56] == 0)
    m.Equation(5*x[38] - x[56] - 5*x[57] - 3*x[58] - 2*x[59] - 4*x[60] - 3*x[61] - 2*x[62] - 5*x[63] + x[64] == 0)
    m.Equation(5*x[43] - x[64] - 5*x[65] - 3*x[66] - 2*x[67] - 4*x[68] - 3*x[69] - 2*x[70] - 5*x[71] + x[72] == 0)
    m.Equation(5*x[48] - x[72] - 5*x[73] - 3*x[74] - 2*x[75] - 4*x[76] - 3*x[77] - 2*x[78] - 5*x[79] + x[80] == 0)
    m.Equation(5*x[55] - x[80] - 5*x[81] - 2*x[82] - 3*x[83] - 2*x[84] - 4*x[85] - 3*x[86] - 2*x[87] - 5*x[88] + x[89] == 0)
    m.Equation(5*x[63] - x[89] - 5*x[90] - 2*x[91] - 3*x[92] - 4*x[93] - 2*x[94] - 4*x[95] - 3*x[96] - 2*x[97]
        - 5*x[98] + x[99] == 0)
    m.Equation(5*x[71] - x[99] - 5*x[100] - 2*x[101] - 3*x[102] - 4*x[103] - 2*x[104] - 5*x[105] - 4*x[106] - 3*x[107]
        - 2*x[108] - 5*x[109] + x[110] == 0)
    m.Equation(5*x[79] - x[110] - 5*x[111] - 2*x[112] - 3*x[113] - 4*x[114] - 2*x[115] - 5*x[116] - 4*x[117]
        - 3*x[118] - 2*x[119] - 5*x[120] + x[121] == 0)
    m.Equation(5*x[88] - x[121] - 5*x[122] - 2*x[123] - 3*x[124] - 4*x[125] - 2*x[126] - 5*x[127] - 4*x[128]
        - 3*x[129] - 2*x[130] - 5*x[131] + x[132] == 0)
    m.Equation(5*x[98] - x[132] - 5*x[133] - 2*x[134] - 3*x[135] - 4*x[136] - 2*x[137] - 5*x[138] - 4*x[139]
        - 3*x[140] - 2*x[141] + x[142] == 0)
    m.Equation(5*x[109] - x[142] - 5*x[143] - 2*x[144] - 3*x[145] - 4*x[146] - 2*x[147] - 5*x[148] - 4*x[149]
        - 3*x[150] - 2*x[151] + x[152] == 0)
    m.Equation(5*x[120] - x[152] - 5*x[153] - 2*x[154] - 3*x[155] - 4*x[156] - 2*x[157] - 5*x[158] - 4*x[159]
        - 3*x[160] - 2*x[161] + x[162] == 0)
    m.Equation(5*x[131] - x[162] - 5*x[163] - 2*x[164] - 3*x[165] - 4*x[166] - 2*x[167] - 5*x[168] - 4*x[169]
        - 3*x[170] - 3*x[171] + x[172] == 0)
    m.Equation(x[182] - x[172] - 5*x[173] - 2*x[174] - 3*x[175] - 4*x[176] - 2*x[177] - 5*x[178] - 4*x[179] - 3*x[180]
        - 3*x[181] == 0)
    m.Equation(x[192] - x[182] - 5*x[183] - 2*x[184] - 3*x[185] - 4*x[186] - 5*x[187] - x[188] - 4*x[189] - x[190]
        - 3*x[191] == 0)
    m.Equation(x[202] - x[192] - 5*x[193] - 2*x[194] - 3*x[195] - 4*x[196] - 5*x[197] - x[198] - 4*x[199] - x[200]
        - 3*x[201] == 0)
    m.Equation(x[211] - x[202] - 2*x[203] - 3*x[204] - 4*x[205] - 5*x[206] - x[207] - 4*x[208] - x[209] - 3*x[210] == 0)
    m.Equation(x[220] - x[211] - 2*x[212] - 3*x[213] - 4*x[214] - 5*x[215] - x[216] - 4*x[217] - x[218] - 3*x[219] == 0)
    m.Equation(x[229] - x[220] - 2*x[221] - 3*x[222] - 4*x[223] - 5*x[224] - x[225] - 4*x[226] - x[227] - 3*x[228] == 0)
    m.Equation(x[238] - x[229] - 2*x[230] - 3*x[231] - 4*x[232] - 5*x[233] - x[234] - 4*x[235] - x[236] - 3*x[237] == 0)
    m.Equation(x[247] - x[238] - 2*x[239] - 4*x[240] - 5*x[241] - x[242] - 4*x[243] - x[244] - 3*x[245] - 5*x[246] == 0)
    m.Equation(3*x[16] - x[247] - 2*x[248] - 4*x[249] - 5*x[250] - x[251] - 4*x[252] - x[253] - 3*x[254] - 5*x[255]
        + x[256] == 0)
    m.Equation(3*x[20] + 3*x[21] - x[256] - 2*x[257] - 4*x[258] - 5*x[259] - x[260] - 4*x[261] - x[262] - 3*x[263]
        - 5*x[264] + x[265] == 0)
    m.Equation(3*x[25] + 3*x[26] - x[265] - 2*x[266] - 4*x[267] - 5*x[268] - x[269] - 4*x[270] - x[271] - 3*x[272]
        - 5*x[273] + x[274] == 0)
    m.Equation(3*x[30] + 3*x[31] - x[274] - 2*x[275] - 4*x[276] - 5*x[277] - x[278] - 4*x[279] - x[280] - x[281]
        - 3*x[282] - 5*x[283] + x[284] == 0)
    m.Equation(3*x[35] + 3*x[36] + 4*x[52] - x[284] - 2*x[285] - 4*x[286] - x[287] - x[288] - 4*x[289] - x[290]
        - x[291] - 3*x[292] - 5*x[293] + x[294] == 0)
    m.Equation(3*x[40] + 3*x[41] + 4*x[60] + 4*x[93] - x[294] - 2*x[295] - 4*x[296] - x[297] - x[298] - 4*x[299]
        - x[300] - x[301] - 3*x[302] - 5*x[303] + x[304] == 0)
    m.Equation(3*x[45] + 3*x[46] + 4*x[68] + 4*x[103] - x[304] - 2*x[305] - 4*x[306] - x[307] - x[308] - 4*x[309]
        - x[310] - x[311] - 3*x[312] - 5*x[313] + x[314] == 0)
    m.Equation(3*x[51] + 3*x[53] + 4*x[76] + 4*x[114] - x[314] - 3*x[315] - 2*x[316] - 4*x[317] - x[318] - x[319]
        - 4*x[320] - x[321] - x[322] - 3*x[323] - 5*x[324] + x[325] == 0)
    m.Equation(3*x[58] + 3*x[61] + 4*x[85] + 4*x[125] - x[325] - 3*x[326] - 2*x[327] - 4*x[328] - x[329] - x[330]
        - 4*x[331] - x[332] - x[333] - 3*x[334] - 5*x[335] + x[336] == 0)
    m.Equation(3*x[66] + 3*x[69] + 4*x[95] + 4*x[136] + x[190] - x[336] - 3*x[337] - 2*x[338] - 4*x[339] - x[340]
        - x[341] - 4*x[342] - x[343] - x[344] - 3*x[345] - 5*x[346] + x[347] == 0)
    m.Equation(3*x[74] + 3*x[77] + 4*x[106] + 4*x[146] + x[200] - x[347] - 3*x[348] - 2*x[349] - 4*x[350] - x[351]
        - x[352] - 4*x[353] - x[354] - x[355] - 5*x[356] + x[357] == 0)
    m.Equation(2*x[59] + 3*x[83] + 3*x[86] + 4*x[117] + 4*x[156] + x[209] - x[357] - 3*x[358] - 2*x[359] - 4*x[360]
        - x[361] - 4*x[362] - x[363] - x[364] - 5*x[365] + x[366] == 0)
    m.Equation(2*x[67] + 3*x[92] + 3*x[96] + 4*x[128] + 4*x[166] + x[218] - x[366] - 3*x[367] - 2*x[368] - 2*x[369]
        - 4*x[370] - x[371] - x[372] - x[373] - 5*x[374] + x[375] == 0)
    m.Equation(2*x[75] + 3*x[102] + 3*x[107] + 4*x[139] + 4*x[176] + x[227] - x[375] - 3*x[376] - 2*x[377] - 4*x[378]
        - x[379] - x[380] - x[381] - 5*x[382] + x[383] == 0)
    m.Equation(2*x[82] + 2*x[84] + 3*x[113] + 3*x[118] + 4*x[149] + 4*x[186] + x[236] - x[383] - 3*x[384] - 2*x[385]
        - 4*x[386] - x[387] - x[388] - x[389] - 5*x[390] + x[391] == 0)
    m.Equation(2*x[91] + 2*x[94] + 3*x[124] + 3*x[129] + 4*x[159] + 4*x[196] + x[244] - x[391] - 3*x[392] - 2*x[393]
        - 4*x[394] - x[395] - x[396] - x[397] - 5*x[398] + x[399] == 0)
    m.Equation(2*x[2] + 2*x[101] + 2*x[104] + 3*x[135] + 3*x[140] + 4*x[169] + 4*x[205] + x[253] - x[399] - 3*x[400]
        - 2*x[401] - 4*x[402] - x[403] - x[404] - x[405] - 5*x[406] + x[407] == 0)
    m.Equation(2*x[4] + 2*x[112] + 2*x[115] + 3*x[145] + 3*x[150] + 4*x[179] + 4*x[214] + x[262] - x[407] - 3*x[408]
        - 2*x[409] - 4*x[410] - x[411] - x[412] - x[413] - 5*x[414] + x[415] == 0)
    m.Equation(2*x[7] + 2*x[123] + 2*x[126] + 3*x[155] + 3*x[160] + 4*x[189] + 4*x[223] + x[271] - x[415] - 3*x[416]
        - 2*x[417] - 4*x[418] - x[419] - x[420] - 5*x[421] + x[422] == 0)
    m.Equation(2*x[10] + 2*x[134] + 2*x[137] + 3*x[165] + 3*x[170] + 4*x[199] + 4*x[232] + x[280] - x[422] - 3*x[423]
        - 2*x[424] - 4*x[425] - x[426] - x[427] - 5*x[428] + x[429] == 0)
    m.Equation(2*x[13] + 2*x[144] + 2*x[147] + 3*x[175] + 3*x[180] + x[188] + 4*x[208] + 4*x[240] + x[290] - x[429]
        - 3*x[430] - 2*x[431] - x[432] - x[433] - 5*x[434] + x[435] == 0)
    m.Equation(2*x[17] + 2*x[154] + 2*x[157] + 3*x[185] + x[198] + 4*x[217] + 4*x[249] + x[300] - x[435] - 3*x[436]
        - 2*x[437] - x[438] - x[439] - 5*x[440] + x[441] == 0)
    m.Equation(2*x[22] + 2*x[164] + 2*x[167] + 3*x[171] + 3*x[195] + x[207] + 4*x[226] + 4*x[258] + x[310] - x[441]
        - 3*x[442] - 2*x[443] - x[444] - x[445] - 5*x[446] + x[447] == 0)
    m.Equation(2*x[27] + 5*x[50] + 2*x[174] + 2*x[177] + 3*x[181] + 3*x[204] + x[216] + 4*x[235] + 4*x[267] + x[321]
        - x[447] - 3*x[448] - 2*x[449] - x[450] - x[451] - 5*x[452] + x[453] == 0)
    m.Equation(2*x[32] + 5*x[57] + 2*x[184] + 3*x[191] + 3*x[213] + x[225] + 4*x[243] + 4*x[276] + x[332] - x[453]
        - 3*x[454] - 2*x[455] - x[456] - x[457] - 5*x[458] + x[459] == 0)
    m.Equation(2*x[37] + 5*x[65] + 5*x[105] + 2*x[194] + 3*x[201] + 3*x[222] + x[234] + 4*x[252] + x[281] + 4*x[286]
        + x[343] - x[459] - 3*x[460] - 2*x[461] - x[462] - x[463] - x[464] - 5*x[465] + x[466] == 0)
    m.Equation(2*x[42] + 5*x[73] + 5*x[116] + 2*x[203] + 3*x[210] + 3*x[231] + x[242] + 4*x[261] + x[291] + 4*x[296]
        + x[354] - x[466] - 3*x[467] - 2*x[468] - x[469] - x[470] - x[471] - 5*x[472] + x[473] == 0)
    m.Equation(2*x[47] + 5*x[81] + 5*x[127] + 2*x[212] + 3*x[219] + x[251] + 4*x[270] + x[301] + 4*x[306] + x[363]
        - x[473] - 3*x[474] - 2*x[475] - x[476] - 3*x[477] - x[478] - x[479] - 5*x[480] + x[481] == 0)
    m.Equation(2*x[54] + 5*x[90] + 5*x[138] + 2*x[221] + 3*x[228] + x[260] + 4*x[279] + x[311] + 4*x[317] + x[372]
        - x[481] - 3*x[482] - 2*x[483] - x[484] - 3*x[485] - x[486] - x[487] - 5*x[488] + x[489] == 0)
    m.Equation(2*x[62] + 5*x[100] + 5*x[148] + 2*x[230] + 3*x[237] + x[269] + 4*x[289] + x[322] + 4*x[328] + x[380]
        - x[489] - 3*x[490] - 2*x[491] - 5*x[492] - x[493] - 3*x[494] - x[495] - x[496] - 5*x[497]
        + x[498] == 0)
    m.Equation(2*x[70] + 5*x[111] + 5*x[158] + 2*x[239] + 3*x[245] + x[278] + 4*x[299] + x[333] + 4*x[339] + x[388]
        - x[498] - 3*x[499] - 2*x[500] - 5*x[501] - x[502] - 3*x[503] - x[504] - x[505] - 5*x[506]
        + x[507] == 0)
    m.Equation(2*x[78] + 5*x[122] + 5*x[168] + 2*x[248] + 3*x[254] + x[288] + 4*x[309] + x[344] + 4*x[350] + x[396]
        - x[507] - 3*x[508] - 2*x[509] - 5*x[510] - 3*x[511] - x[512] - x[513] - 5*x[514] + x[515] == 0)
    m.Equation(2*x[87] + 5*x[133] + 5*x[178] + 2*x[257] + 3*x[263] + x[298] + 4*x[320] + x[355] + 4*x[360] + x[404]
        - x[515] - 3*x[516] - 2*x[517] - 5*x[518] - 3*x[519] - x[520] - x[521] - 5*x[522] + x[523] == 0)
    m.Equation(2*x[97] + 5*x[143] + 5*x[187] + 2*x[266] + 3*x[272] + x[308] + 4*x[331] + x[364] + 4*x[370] + x[412]
        - x[523] - 3*x[524] - 2*x[525] - 5*x[526] - 3*x[527] - x[528] - x[529] - 5*x[530] + x[531] == 0)
    m.Equation(2*x[108] + 5*x[153] + 5*x[197] + 5*x[246] + 2*x[275] + 3*x[282] + x[319] + 4*x[342] + x[373] + 4*x[378]
        + x[420] - x[531] - 3*x[532] - 2*x[533] - 5*x[534] - 3*x[535] - x[536] - x[537] - 5*x[538]
        + x[539] == 0)
    m.Equation(2*x[119] + 5*x[163] + 5*x[206] + 5*x[255] + 2*x[285] + 3*x[292] + x[330] + 4*x[353] + x[381] + 4*x[386]
        + x[427] - x[539] - 3*x[540] - 2*x[541] - 5*x[542] - 3*x[543] - x[544] - x[545] - 5*x[546]
        + x[547] == 0)
    m.Equation(2*x[130] + 5*x[173] + 5*x[215] + 5*x[264] + 2*x[295] + 3*x[302] + x[341] + 4*x[362] + x[389] + 4*x[394]
        + x[433] - x[547] - 3*x[548] - 2*x[549] - 5*x[550] - 3*x[551] - x[552] - x[553] - x[554]
        - 5*x[555] + x[556] == 0)
    m.Equation(2*x[141] + 5*x[183] + 5*x[224] + 5*x[273] + 2*x[305] + 3*x[312] + x[352] + x[397] + 4*x[402] + x[439]
        - x[556] - 3*x[557] - 2*x[558] - 5*x[559] - 3*x[560] - x[561] - x[562] - x[563] - 5*x[564]
        + x[565] == 0)
    m.Equation(2*x[151] + 5*x[193] + 5*x[233] + 5*x[283] + 2*x[316] + 3*x[323] + x[405] + 4*x[410] + x[445] - x[565]
        - 3*x[566] - 2*x[567] - 5*x[568] - 3*x[569] - x[570] - x[571] - x[572] - 5*x[573] + x[574] == 0)
    m.Equation(2*x[161] + 5*x[241] + 5*x[293] + 2*x[327] + 3*x[334] + x[413] + 4*x[418] + x[451] - x[574] - 3*x[575]
        - 2*x[576] - 5*x[577] - 3*x[578] - x[579] - x[580] - x[581] - 5*x[582] + x[583] == 0)
    m.Equation(5*x[250] + x[287] + 5*x[303] + 2*x[338] + 3*x[345] + 4*x[425] + x[457] - x[583] - 3*x[584] - 2*x[585]
        - 5*x[586] - 3*x[587] - x[588] - x[589] - x[590] + x[591] == 0)
    m.Equation(5*x[259] + x[297] + 5*x[313] + 2*x[349] + x[463] + 5*x[492] - x[591] - 3*x[592] - 2*x[593] - 5*x[594]
        - 3*x[595] - x[596] - x[597] - x[598] + x[599] == 0)
    m.Equation(5*x[268] + x[307] + 5*x[324] + 2*x[359] + x[470] + 5*x[501] - x[599] - 3*x[600] - 2*x[601] - 5*x[602]
        - 3*x[603] - x[604] - x[605] - x[606] + x[607] == 0)
    m.Equation(5*x[277] + x[318] + 5*x[335] + 2*x[369] + x[478] + 5*x[510] - x[607] - 3*x[608] - 5*x[609] - 3*x[610]
        - x[611] - x[612] - x[613] + x[614] == 0)
    m.Equation(x[329] + 5*x[346] + x[486] + 5*x[518] - x[614] - 3*x[615] - 5*x[616] - 3*x[617] - x[618] - x[619]
        - x[620] - 2*x[621] + x[622] == 0)
    m.Equation(x[340] + 5*x[356] + x[495] + 5*x[526] - x[622] - 3*x[623] - 5*x[624] - 4*x[625] - 3*x[626] - x[627]
        - x[628] - x[629] - 2*x[630] + x[631] == 0)
    m.Equation(x[351] + 5*x[365] + x[504] + 5*x[534] - x[631] - 3*x[632] - 5*x[633] - 4*x[634] - 3*x[635] - x[636]
        - x[637] - x[638] - 2*x[639] + x[640] == 0)
    m.Equation(x[361] + 5*x[374] + x[512] + 5*x[542] - x[640] - 3*x[641] - 5*x[642] - 4*x[643] - 3*x[644] - x[645]
        - x[646] - x[647] - 2*x[648] + x[649] == 0)
    m.Equation(x[371] + 5*x[382] + x[520] + 5*x[550] - x[649] - 3*x[650] - 5*x[651] - 4*x[652] - 3*x[653] - x[654]
        - x[655] - x[656] - 2*x[657] + x[658] == 0)
    m.Equation(x[379] + 5*x[390] + x[528] + 5*x[559] - x[658] - 3*x[659] - 5*x[660] - 4*x[661] - 3*x[662] - x[663]
        - x[664] - x[665] - 2*x[666] + x[667] == 0)
    m.Equation(x[387] + 5*x[398] + x[536] + 5*x[568] - x[667] - 3*x[668] - 5*x[669] - 4*x[670] - 3*x[671] - x[672]
        - x[673] - x[674] - 2*x[675] - 2*x[676] + x[677] == 0)
    m.Equation(3*x[315] + x[395] + 5*x[406] + x[544] + 5*x[577] - x[677] - 3*x[678] - 5*x[679] - 4*x[680] - 3*x[681]
        - x[682] - 2*x[683] - 2*x[684] - 4*x[685] + x[686] == 0)
    m.Equation(3*x[326] + x[403] + 5*x[414] + x[552] + 5*x[586] - x[686] - 3*x[687] - 5*x[688] - 4*x[689] - 3*x[690]
        - x[691] - 2*x[692] - 2*x[693] - 2*x[694] - 4*x[695] + x[696] == 0)
    m.Equation(3*x[337] + x[411] + 5*x[421] + x[561] + 5*x[594] - x[696] - 3*x[697] - 5*x[698] - 4*x[699] - 3*x[700]
        - x[701] - 2*x[702] - 2*x[703] - 2*x[704] - 4*x[705] + x[706] == 0)
    m.Equation(3*x[348] + 2*x[368] + x[419] + 5*x[428] + x[570] + 5*x[602] - x[706] - 3*x[707] - 5*x[708] - 4*x[709]
        - x[710] - 2*x[711] - 2*x[712] - 2*x[713] - 4*x[714] + x[715] == 0)
    m.Equation(3*x[358] + 2*x[377] + x[426] + 5*x[434] + x[553] + x[579] + 5*x[609] - x[715] - 3*x[716] - x[717]
        - 5*x[718] - 4*x[719] - x[720] - 2*x[721] - 2*x[722] - 2*x[723] - 4*x[724] + x[725] == 0)
    m.Equation(3*x[367] + 2*x[385] + x[432] + 5*x[440] + x[464] + x[562] + x[588] + 5*x[616] - x[725] - 3*x[726]
        - x[727] - 5*x[728] - 4*x[729] - x[730] - 2*x[731] - 2*x[732] - 2*x[733] - 4*x[734] + x[735] == 0)
    m.Equation(3*x[376] + 2*x[393] + x[438] + 5*x[446] + x[471] + 3*x[477] + x[571] + x[596] + 5*x[624] - x[735]
        - 3*x[736] - 5*x[737] - x[738] - 5*x[739] - 4*x[740] - x[741] - 2*x[742] - 2*x[743] - 2*x[744]
        - 4*x[745] + x[746] == 0)
    m.Equation(3*x[384] + 2*x[401] + x[444] + 5*x[452] + x[479] + 3*x[485] + x[580] + x[604] + 5*x[633] - x[746]
        - 3*x[747] - 5*x[748] - x[749] - 5*x[750] - 4*x[751] - x[752] - 2*x[753] - 2*x[754] - 2*x[755]
        - 4*x[756] + x[757] == 0)
    m.Equation(3*x[392] + 2*x[409] + x[450] + 5*x[458] + x[487] + 3*x[494] + x[589] + x[611] + 5*x[642] - x[757]
        - 3*x[758] - 5*x[759] - x[760] - 5*x[761] - 4*x[762] - x[763] - 2*x[764] - 2*x[765] - 2*x[766]
        - 4*x[767] + x[768] == 0)
    m.Equation(3*x[400] + 2*x[417] + x[456] + 5*x[465] + x[496] + 3*x[503] + x[597] + x[618] + 5*x[651] - x[768]
        - 3*x[769] - 5*x[770] - x[771] - 5*x[772] - 4*x[773] - x[774] - 2*x[775] - 2*x[776] - 2*x[777]
        - 4*x[778] + x[779] == 0)
    m.Equation(3*x[408] + 2*x[424] + x[462] + 5*x[472] + x[505] + 3*x[511] + x[605] + x[627] + 5*x[660] - x[779]
        - 3*x[780] - 5*x[781] - x[782] - 5*x[783] - 4*x[784] - x[785] - 2*x[786] - 2*x[787] - 2*x[788]
        - 4*x[789] + x[790] == 0)
    m.Equation(3*x[416] + 2*x[431] + x[469] + 5*x[480] + x[513] + 3*x[519] + x[612] + x[636] + 5*x[669] - x[790]
        - 3*x[791] - 5*x[792] - x[793] - 4*x[794] - x[795] - 2*x[796] - 2*x[797] - 2*x[798] - 4*x[799]
        + x[800] == 0)
    m.Equation(3*x[423] + 2*x[437] + x[476] + 5*x[488] + x[521] + 3*x[527] + x[619] + 2*x[621] + x[645] + 5*x[679]
        - x[800] - 5*x[801] - 4*x[802] - 3*x[803] - 4*x[804] - x[805] - 2*x[806] - 2*x[807] - 2*x[808]
        - 4*x[809] + x[810] == 0)
    m.Equation(3*x[430] + 2*x[443] + x[484] + 5*x[497] + x[529] + 3*x[535] + x[628] + 2*x[630] + x[654] + 5*x[688]
        - x[810] - 5*x[811] - 4*x[812] - 3*x[813] - x[814] - 2*x[815] - 2*x[816] - 4*x[817] - 2*x[818]
        - 4*x[819] + x[820] == 0)
    m.Equation(3*x[436] + 2*x[449] + x[493] + 5*x[506] + x[537] + 3*x[543] + x[637] + 2*x[639] + x[663] + 5*x[698]
        - x[820] - 5*x[821] - 4*x[822] - 3*x[823] - x[824] - 2*x[825] - 2*x[826] - 4*x[827] - 2*x[828]
        - 4*x[829] + x[830] == 0)
    m.Equation(3*x[442] + 2*x[455] + x[502] + 5*x[514] + x[545] + 3*x[551] + x[646] + 2*x[648] + x[672] + 5*x[708]
        - x[830] - 5*x[831] - 4*x[832] - 3*x[833] - x[834] - 2*x[835] - 2*x[836] - 4*x[837] - 2*x[838]
        - 4*x[839] + x[840] == 0)
    m.Equation(3*x[448] + 2*x[461] + 5*x[522] + x[554] + 3*x[560] + x[655] + 2*x[657] + 2*x[676] + 5*x[718] - x[840]
        - 5*x[841] - 4*x[842] - 3*x[843] - x[844] - 2*x[845] - 2*x[846] - 4*x[847] - 2*x[848] - 4*x[849]
        + x[850] == 0)
    m.Equation(3*x[454] + 2*x[468] + 5*x[530] + x[563] + 3*x[569] + x[664] + 2*x[666] + 2*x[684] + 5*x[728] - x[850]
        - 5*x[851] - 4*x[852] - 3*x[853] - 2*x[854] - x[855] - 2*x[856] - 2*x[857] - 4*x[858] - 2*x[859]
        - 4*x[860] + x[861] == 0)
    m.Equation(3*x[460] + 2*x[475] + 5*x[538] + x[572] + 3*x[578] + x[673] + 2*x[675] + 2*x[694] + 5*x[739] - x[861]
        - 5*x[862] - 4*x[863] - 3*x[864] - 2*x[865] - x[866] - 2*x[867] - 2*x[868] - 4*x[869] - 4*x[870]
        + x[871] == 0)
    m.Equation(3*x[467] + 2*x[483] + 5*x[546] + x[581] + 3*x[587] + x[682] + 2*x[683] + 2*x[704] + 5*x[750] - x[871]
        - 5*x[872] - 4*x[873] - 3*x[874] - 2*x[875] - x[876] - 2*x[877] - 2*x[878] - 4*x[879] - 4*x[880]
        + x[881] == 0)
    m.Equation(3*x[474] + 2*x[491] + 5*x[555] + x[590] + 3*x[595] + x[691] + 2*x[693] + 2*x[713] + 5*x[761] - x[881]
        - 5*x[882] - 4*x[883] - 4*x[884] - 3*x[885] - 2*x[886] - x[887] - 2*x[888] - 3*x[889] - 2*x[890]
        - 4*x[891] - 4*x[892] + x[893] == 0)
    m.Equation(3*x[482] + 2*x[500] + 5*x[564] + x[598] + 3*x[603] + x[701] + 2*x[703] + x[717] + 2*x[723] + 5*x[772]
        - x[893] - 5*x[894] - 4*x[895] - 4*x[896] - 3*x[897] - 2*x[898] - x[899] - 2*x[900] - 3*x[901]
        - 2*x[902] - 4*x[903] - 4*x[904] + x[905] == 0)
    m.Equation(3*x[490] + 2*x[509] + 5*x[573] + x[606] + 3*x[610] + x[710] + 2*x[712] + x[727] + 2*x[733] + 5*x[783]
        - x[905] - 5*x[906] - 4*x[907] - 4*x[908] - 3*x[909] - 2*x[910] - x[911] - 2*x[912] - 3*x[913]
        - 4*x[914] - 4*x[915] + x[916] == 0)
    m.Equation(3*x[499] + 2*x[517] + 5*x[582] + x[613] + 3*x[617] + x[720] + 2*x[722] + x[738] + 2*x[744] - x[916]
        - 5*x[917] - 4*x[918] - 4*x[919] - 3*x[920] - 2*x[921] - x[922] - 2*x[923] - 3*x[924] - 4*x[925]
        - 4*x[926] + x[927] == 0)
    m.Equation(3*x[508] + 2*x[525] + x[620] + 3*x[626] + x[730] + 2*x[732] + x[749] + 2*x[755] - x[927] - 5*x[928]
        - 4*x[929] - 4*x[930] - 3*x[931] - 2*x[932] - x[933] - 2*x[934] - 3*x[935] - 4*x[936] - 4*x[937]
        + x[938] == 0)
    m.Equation(3*x[516] + 2*x[533] + x[629] + 3*x[635] + x[741] + 2*x[743] + x[760] + 2*x[766] - x[938] - 5*x[939]
        - 4*x[940] - 4*x[941] - 2*x[942] - x[943] - 2*x[944] - 3*x[945] - 4*x[946] - 4*x[947] + x[948] == 0)
    m.Equation(2*x[541] + x[638] + 3*x[644] + x[752] + 2*x[754] + x[771] + 2*x[777] + 4*x[802] - x[948] - 3*x[949]
        - 5*x[950] - 4*x[951] - 4*x[952] - 2*x[953] - x[954] - 2*x[955] - 3*x[956] - 4*x[957] - 4*x[958]
        + x[959] == 0)
    m.Equation(2*x[549] + x[647] + 3*x[653] + 4*x[685] + x[763] + 2*x[765] + x[782] + 2*x[788] + 4*x[812] - x[959]
        - 3*x[960] - 5*x[961] - 4*x[962] - 4*x[963] - 2*x[964] - x[965] - 2*x[966] - 3*x[967] - 4*x[968]
        - 4*x[969] + x[970] == 0)
    m.Equation(2*x[558] + x[656] + 3*x[662] + 4*x[695] + x[774] + 2*x[776] + x[793] + 2*x[798] + 4*x[822] - x[970]
        - 3*x[971] - 5*x[972] - 4*x[973] - 4*x[974] - 2*x[975] - x[976] - 2*x[977] - 3*x[978] - 4*x[979]
        - 4*x[980] - 4*x[981] + x[982] == 0)
    m.Equation(2*x[567] + x[665] + 3*x[671] + 4*x[705] + x[785] + 2*x[787] + 2*x[808] + 4*x[832] - x[982] - 3*x[983]
        - 5*x[984] - 4*x[985] - 2*x[986] - x[987] - 3*x[988] - 4*x[989] - 4*x[990] - 4*x[991] + x[992] == 0)
    m.Equation(2*x[576] + x[674] + 3*x[681] + 4*x[714] + x[795] + 2*x[797] + 2*x[818] + 4*x[842] - x[992] - 3*x[993]
        - 5*x[994] - 4*x[995] - 2*x[996] - x[997] - 4*x[998] - 4*x[999] - 4*x[1000] + x[1001] == 0)
    m.Equation(2*x[585] + 3*x[690] + 4*x[724] + x[805] + 2*x[807] + 2*x[828] + 4*x[852] - x[1001] - 3*x[1002]
        - 5*x[1003] - 4*x[1004] - 2*x[1005] - x[1006] - 4*x[1007] - 4*x[1008] + x[1009] == 0)
    m.Equation(2*x[593] + 3*x[700] + 4*x[734] + x[814] + 2*x[816] + 2*x[838] + 4*x[863] - x[1009] - 3*x[1010]
        - 5*x[1011] - 4*x[1012] - 2*x[1013] - x[1014] - 4*x[1015] + x[1016] == 0)
    m.Equation(3*x[524] + 2*x[601] + 4*x[745] + x[824] + 2*x[826] + 2*x[848] + 4*x[873] - x[1016] - 3*x[1017]
        - 5*x[1018] - 4*x[1019] - 2*x[1020] - x[1021] - 4*x[1022] + x[1023] == 0)
    m.Equation(3*x[532] + 4*x[756] + x[834] + 2*x[836] + 2*x[859] + 4*x[883] - x[1023] - 3*x[1024] - 5*x[1025]
        - 4*x[1026] - 2*x[1027] - 4*x[1028] + x[1029] == 0)
    m.Equation(3*x[540] + 5*x[737] + 4*x[767] + x[844] + 2*x[846] + 4*x[895] - x[1029] - 3*x[1030] - 5*x[1031]
        - 4*x[1032] - 2*x[1033] - 4*x[1034] + x[1035] == 0)
    m.Equation(3*x[548] + 5*x[748] + 4*x[778] + x[855] + 2*x[857] + 4*x[907] - x[1035] - 3*x[1036] - 5*x[1037]
        - 4*x[1038] - 2*x[1039] - 4*x[1040] - x[1041] + x[1042] == 0)
    m.Equation(3*x[557] + 5*x[759] + 4*x[789] + x[866] + 2*x[868] + 3*x[889] + 4*x[918] - x[1042] - 3*x[1043]
        - 5*x[1044] - 4*x[1045] - 2*x[1046] - 4*x[1047] - x[1048] + x[1049] == 0)
    m.Equation(3*x[566] + 4*x[625] + 5*x[770] + 4*x[799] + x[876] + 2*x[878] + 3*x[901] + 4*x[929] - x[1049]
        - 3*x[1050] - 5*x[1051] - x[1052] - 2*x[1053] - 4*x[1054] - x[1055] + x[1056] == 0)
    m.Equation(3*x[575] + 4*x[634] + 5*x[781] + 4*x[809] + 2*x[854] + x[887] + 2*x[890] + 3*x[913] + 4*x[940]
        - x[1056] - 3*x[1057] - x[1058] - 2*x[1059] - 4*x[1060] - x[1061] + x[1062] == 0)
    m.Equation(3*x[584] + 4*x[643] + 5*x[792] + 4*x[819] + 2*x[865] + x[899] + 2*x[902] + 3*x[924] + 4*x[951]
        - x[1062] - 3*x[1063] - x[1064] - 2*x[1065] - 4*x[1066] - x[1067] + x[1068] == 0)
    m.Equation(3*x[592] + 4*x[652] + 5*x[801] + 4*x[829] + 2*x[875] + x[911] + 3*x[935] + 4*x[962] - x[1068]
        - 3*x[1069] - x[1070] - 2*x[1071] - 5*x[1072] - 4*x[1073] - x[1074] + x[1075] == 0)
    m.Equation(3*x[600] + 4*x[661] + 5*x[811] + 4*x[839] + 2*x[886] + x[922] + 3*x[945] + 4*x[973] - x[1075]
        - 3*x[1076] - x[1077] - 2*x[1078] - 5*x[1079] - 4*x[1080] - x[1081] + x[1082] == 0)
    m.Equation(3*x[608] + 4*x[670] + 2*x[692] + 5*x[821] + 4*x[849] + 2*x[898] + x[933] + 3*x[956] - x[1082]
        - 3*x[1083] - 4*x[1084] - x[1085] - 2*x[1086] - 5*x[1087] - 4*x[1088] - x[1089] + x[1090] == 0)
    m.Equation(3*x[615] + 4*x[680] + 2*x[702] + 5*x[831] + 4*x[860] + 4*x[884] + 2*x[910] + x[943] + 3*x[967]
        - x[1090] - 2*x[1091] - 3*x[1092] - 4*x[1093] - x[1094] - 2*x[1095] - 5*x[1096] - 4*x[1097]
        - x[1098] + x[1099] == 0)
    m.Equation(3*x[623] + 4*x[689] + 2*x[711] + 5*x[841] + 4*x[870] + 4*x[896] + 2*x[921] + x[954] + 3*x[978]
        - x[1099] - 2*x[1100] - 3*x[1101] - 2*x[1102] - x[1103] - 4*x[1104] - x[1105] - 2*x[1106]
        - 5*x[1107] - 4*x[1108] - x[1109] + x[1110] == 0)
    m.Equation(3*x[632] + 4*x[699] + 2*x[721] + 3*x[803] + 5*x[851] + 4*x[880] + 4*x[908] + 2*x[932] + x[965]
        + 3*x[988] - x[1110] - 2*x[1111] - 3*x[1112] - 2*x[1113] - x[1114] - 4*x[1115] - x[1116]
        - 2*x[1117] - 5*x[1118] - 4*x[1119] - x[1120] + x[1121] == 0)
    m.Equation(3*x[641] + 4*x[709] + 2*x[731] + 3*x[813] + 5*x[862] + 4*x[892] + 4*x[919] + 2*x[942] + x[976]
        - x[1121] - 2*x[1122] - 3*x[1123] - 5*x[1124] - 2*x[1125] - x[1126] - 4*x[1127] - x[1128]
        - 2*x[1129] - 5*x[1130] - 4*x[1131] - x[1132] + x[1133] == 0)
    m.Equation(3*x[650] + 4*x[719] + 2*x[742] + 3*x[823] + 5*x[872] + 4*x[904] + 4*x[930] + 2*x[953] + x[987]
        - x[1133] - 2*x[1134] - 3*x[1135] - 5*x[1136] - 2*x[1137] - x[1138] - 4*x[1139] - x[1140]
        - 2*x[1141] - 5*x[1142] - 4*x[1143] - x[1144] + x[1145] == 0)
    m.Equation(3*x[659] + 4*x[729] + 2*x[753] + 3*x[833] + 5*x[882] + 4*x[915] + 4*x[941] + 2*x[964] + x[997]
        - x[1145] - 2*x[1146] - 3*x[1147] - 5*x[1148] - 2*x[1149] - x[1150] - 4*x[1151] - x[1152]
        - 2*x[1153] - 5*x[1154] - 4*x[1155] - x[1156] + x[1157] == 0)
    m.Equation(3*x[668] + 4*x[740] + 2*x[764] + 4*x[817] + 3*x[843] + 5*x[894] + 4*x[926] + 4*x[952] + 2*x[975]
        + x[1006] + x[1052] - x[1157] - 2*x[1158] - 3*x[1159] - 5*x[1160] - 2*x[1161] - x[1162]
        - 4*x[1163] - x[1164] - 2*x[1165] - 5*x[1166] - 4*x[1167] - x[1168] + x[1169] == 0)
    m.Equation(3*x[678] + 4*x[751] + 2*x[775] + 4*x[827] + 3*x[853] + 5*x[906] + 4*x[937] + 4*x[963] + 2*x[986]
        + x[1014] + x[1058] - x[1169] - 2*x[1170] - 3*x[1171] - 5*x[1172] - 2*x[1173] - x[1174]
        - 4*x[1175] - x[1176] - 2*x[1177] - 5*x[1178] - 4*x[1179] + x[1180] == 0)
    m.Equation(3*x[687] + 4*x[762] + 2*x[786] + 4*x[837] + 3*x[864] + 5*x[917] + 4*x[947] + 4*x[974] + 2*x[996]
        + x[1021] + x[1064] - x[1180] - 2*x[1181] - 3*x[1182] - 5*x[1183] - 2*x[1184] - x[1185]
        - 4*x[1186] - x[1187] - 2*x[1188] - 5*x[1189] - 4*x[1190] + x[1191] == 0)
    m.Equation(3*x[697] + 4*x[773] + 2*x[796] + 4*x[847] + 3*x[874] + 5*x[928] + 4*x[958] + 4*x[985] + 2*x[1005]
        + x[1070] + 4*x[1084] - x[1191] - 2*x[1192] - 3*x[1193] - 5*x[1194] - 2*x[1195] - x[1196]
        - 4*x[1197] - x[1198] - 2*x[1199] - 5*x[1200] - 4*x[1201] + x[1202] == 0)
    m.Equation(3*x[707] + 4*x[784] + 2*x[806] + 4*x[858] + 3*x[885] + 5*x[939] + 4*x[969] + 4*x[995] + 2*x[1013]
        + x[1077] + 4*x[1093] + x[1103] - x[1202] - 2*x[1203] - 3*x[1204] - 5*x[1205] - 2*x[1206]
        - x[1207] - 4*x[1208] - x[1209] - x[1210] - 2*x[1211] - 5*x[1212] - 4*x[1213] + x[1214] == 0)
    m.Equation(3*x[716] + 4*x[794] + 2*x[815] + 4*x[869] + 3*x[897] + 5*x[950] + 4*x[981] + 4*x[1004] + 2*x[1020]
        + x[1085] + 4*x[1104] + x[1114] - x[1214] - 2*x[1215] - 3*x[1216] - 5*x[1217] - 2*x[1218]
        - x[1219] - 4*x[1220] - x[1221] - 5*x[1222] - x[1223] - 2*x[1224] - 5*x[1225] - 4*x[1226]
        + x[1227] == 0)
    m.Equation(3*x[726] + 4*x[804] + 2*x[825] + 4*x[879] + 3*x[909] + 5*x[961] + 4*x[991] + 4*x[1012] + 2*x[1027]
        + 2*x[1091] + x[1094] + 4*x[1115] + x[1126] - x[1227] - 2*x[1228] - 3*x[1229] - 5*x[1230]
        - 2*x[1231] - x[1232] - 4*x[1233] - x[1234] - 5*x[1235] - x[1236] - 2*x[1237] - 5*x[1238]
        - 4*x[1239] + x[1240] == 0)
    m.Equation(3*x[736] + 2*x[835] + 4*x[891] + 3*x[920] + 5*x[972] + 4*x[1000] + 4*x[1019] + 2*x[1033] + 2*x[1100]
        + 2*x[1102] + x[1105] + 4*x[1127] + x[1138] - x[1240] - 2*x[1241] - 3*x[1242] - 5*x[1243]
        - 2*x[1244] - x[1245] - 4*x[1246] - x[1247] - 5*x[1248] - x[1249] - 2*x[1250] - 5*x[1251]
        + x[1252] == 0)
    m.Equation(3*x[747] + 2*x[845] + 4*x[903] + 3*x[931] + 5*x[984] + 4*x[1026] + 2*x[1039] + 2*x[1111] + 2*x[1113]
        + x[1116] + 4*x[1139] + x[1150] - x[1252] - 2*x[1253] - 5*x[1254] - 2*x[1255] - x[1256]
        - 4*x[1257] - x[1258] - 5*x[1259] - x[1260] - 2*x[1261] - 5*x[1262] + x[1263] == 0)
    m.Equation(3*x[758] + 2*x[856] + 4*x[914] + 5*x[994] + 4*x[1032] + 2*x[1046] + 5*x[1072] + 2*x[1122] + 2*x[1125]
        + x[1128] + 4*x[1151] + x[1162] - x[1263] - 2*x[1264] - 2*x[1265] - x[1266] - 4*x[1267] - x[1268]
        - 5*x[1269] - x[1270] - 5*x[1271] + x[1272] == 0)
    m.Equation(3*x[769] + 2*x[867] + 4*x[925] + 5*x[1003] + 4*x[1038] + 2*x[1053] + 5*x[1079] + 2*x[1134] + 2*x[1137]
        + x[1140] + 4*x[1163] + x[1174] - x[1272] - 2*x[1273] - 2*x[1274] - x[1275] - 4*x[1276] - x[1277]
        - 5*x[1278] - x[1279] - 5*x[1280] + x[1281] == 0)
    m.Equation(3*x[780] + 2*x[877] + 4*x[936] + 5*x[1011] + 4*x[1045] + 2*x[1059] + 5*x[1087] + 5*x[1124] + 2*x[1146]
        + 2*x[1149] + x[1152] + 4*x[1175] + x[1185] - x[1281] - 2*x[1282] - 2*x[1283] - x[1284]
        - 4*x[1285] - x[1286] - 5*x[1287] - x[1288] - 5*x[1289] + x[1290] == 0)
    m.Equation(3*x[791] + 2*x[888] + 4*x[946] + 5*x[1018] + 2*x[1065] + 5*x[1096] + 5*x[1136] + 2*x[1158] + 2*x[1161]
        + x[1164] + 4*x[1186] + x[1196] + x[1210] - x[1290] - 2*x[1291] - 2*x[1292] - x[1293] - 4*x[1294]
        - x[1295] - 5*x[1296] - x[1297] - 5*x[1298] + x[1299] == 0)
    m.Equation(2*x[900] + 4*x[957] + 5*x[1025] + 2*x[1071] + 5*x[1107] + 5*x[1148] + 2*x[1170] + 2*x[1173] + x[1176]
        + 4*x[1197] + x[1207] + x[1223] - x[1299] - 2*x[1300] - 2*x[1301] - x[1302] - 3*x[1303] - x[1304]
        - 5*x[1305] - x[1306] - 5*x[1307] + x[1308] == 0)
    m.Equation(2*x[912] + 4*x[968] + 5*x[1031] + 2*x[1078] + 5*x[1118] + 5*x[1160] + 2*x[1181] + 2*x[1184] + x[1187]
        + 4*x[1208] + x[1219] + x[1236] - x[1308] - 2*x[1309] - 2*x[1310] - x[1311] - 3*x[1312]
        - 5*x[1313] - x[1314] - 5*x[1315] + x[1316] == 0)
    m.Equation(2*x[923] + 4*x[979] + 5*x[1037] + 2*x[1086] + 5*x[1130] + 5*x[1172] + 2*x[1192] + 2*x[1195] + x[1198]
        + 4*x[1220] + x[1232] + x[1249] - x[1316] - 2*x[1317] - 2*x[1318] - x[1319] - 3*x[1320]
        - 5*x[1321] - x[1322] - 5*x[1323] + x[1324] == 0)
    m.Equation(2*x[934] + 4*x[989] + 5*x[1044] + 2*x[1095] + 5*x[1142] + 5*x[1183] + 2*x[1203] + 2*x[1206] + x[1209]
        + 4*x[1233] + x[1245] + x[1260] - x[1324] - 2*x[1325] - 2*x[1326] - x[1327] - 3*x[1328]
        - 5*x[1329] - x[1330] - 5*x[1331] + x[1332] == 0)
    m.Equation(2*x[944] + 4*x[998] + 5*x[1051] + 2*x[1106] + 5*x[1154] + 5*x[1194] + 2*x[1215] + 2*x[1218] + x[1221]
        + 4*x[1246] + x[1256] + x[1270] - x[1332] - 2*x[1333] - 2*x[1334] - x[1335] - 3*x[1336]
        - 5*x[1337] - x[1338] - 5*x[1339] + x[1340] == 0)
    m.Equation(2*x[955] + 4*x[1007] + 2*x[1117] + 5*x[1166] + 5*x[1205] + 2*x[1228] + 2*x[1231] + x[1234] + 4*x[1257]
        + x[1266] + x[1279] - x[1340] - 2*x[1341] - 2*x[1342] - x[1343] - 3*x[1344] - 5*x[1345] - x[1346]
        - x[1347] - 5*x[1348] + x[1349] == 0)
    m.Equation(2*x[966] + 2*x[1129] + 5*x[1178] + 5*x[1217] + 2*x[1241] + 2*x[1244] + x[1247] + 4*x[1267] + x[1275]
        + x[1288] - x[1349] - 2*x[1350] - 2*x[1351] - 3*x[1352] - 5*x[1353] - x[1354] - x[1355]
        - 5*x[1356] + x[1357] == 0)
    m.Equation(3*x[949] + 2*x[977] + x[1041] + 2*x[1141] + 5*x[1189] + 5*x[1230] + 2*x[1253] + 2*x[1255] + x[1258]
        + 4*x[1276] + x[1284] + x[1297] - x[1357] - 2*x[1358] - 2*x[1359] - 3*x[1360] - 5*x[1361]
        - x[1362] - x[1363] - 5*x[1364] + x[1365] == 0)
    m.Equation(3*x[960] + x[1048] + 2*x[1153] + 5*x[1200] + 5*x[1243] + 2*x[1264] + 2*x[1265] + x[1268] + 4*x[1285]
        + x[1293] + x[1306] - x[1365] - 2*x[1366] - 2*x[1367] - 3*x[1368] - 5*x[1369] - x[1370] - x[1371]
        - 5*x[1372] + x[1373] == 0)
    m.Equation(3*x[971] + x[1055] + 2*x[1165] + 5*x[1212] + 5*x[1254] + 2*x[1273] + 2*x[1274] + x[1277] + 4*x[1294]
        + x[1302] + x[1314] - x[1373] - 2*x[1374] - 2*x[1375] - 3*x[1376] - x[1377] - x[1378] - 5*x[1379]
        + x[1380] == 0)
    m.Equation(3*x[983] + x[1061] + 2*x[1177] + 5*x[1225] + 2*x[1282] + 2*x[1283] + x[1286] + x[1311] + x[1322]
        - x[1380] - 2*x[1381] - 2*x[1382] - 3*x[1383] - x[1384] - 5*x[1385] + x[1386] == 0)
    m.Equation(3*x[993] + x[1067] + 2*x[1188] + 5*x[1238] + 2*x[1291] + 2*x[1292] + x[1295] + x[1319] + x[1330]
        - x[1386] - 2*x[1387] - 2*x[1388] - 3*x[1389] - x[1390] - 5*x[1391] + x[1392] == 0)
    m.Equation(3*x[1002] + x[1074] + 2*x[1199] + 5*x[1251] + 2*x[1300] + 2*x[1301] + x[1304] + x[1327] + x[1338]
        - x[1392] - 2*x[1393] - 2*x[1394] - 3*x[1395] - 5*x[1396] + x[1397] == 0)
    m.Equation(4*x[980] + 3*x[1010] + x[1081] + 2*x[1211] + 5*x[1262] + 2*x[1309] + 2*x[1310] + x[1335] + x[1346]
        - x[1397] - 2*x[1398] - 2*x[1399] - 3*x[1400] - 5*x[1401] + x[1402] == 0)
    m.Equation(4*x[990] + 3*x[1017] + x[1089] + 2*x[1224] + 5*x[1271] + 2*x[1317] + 2*x[1318] + x[1343] + x[1354]
        - x[1402] - 2*x[1403] - 2*x[1404] - 3*x[1405] - 5*x[1406] + x[1407] == 0)
    m.Equation(4*x[999] + 3*x[1024] + x[1098] + 2*x[1237] + 5*x[1280] + 2*x[1325] + 2*x[1326] + x[1362] - x[1407]
        - 2*x[1408] - 2*x[1409] - 3*x[1410] - 5*x[1411] + x[1412] == 0)
    m.Equation(4*x[1008] + 3*x[1030] + x[1109] + 2*x[1250] + 5*x[1289] + 2*x[1333] + 2*x[1334] + x[1370] - x[1412]
        - 2*x[1413] - 2*x[1414] - 3*x[1415] - 5*x[1416] + x[1417] == 0)
    m.Equation(4*x[1015] + 3*x[1036] + x[1120] + 2*x[1261] + 5*x[1298] + 3*x[1303] + 2*x[1341] + 2*x[1342] + x[1377]
        - x[1417] - 2*x[1418] - 2*x[1419] - 3*x[1420] - 5*x[1421] + x[1422] == 0)
    m.Equation(4*x[1022] + 3*x[1043] + x[1132] + 5*x[1307] + 3*x[1312] + 2*x[1350] + 2*x[1351] - x[1422] - 2*x[1423]
        - 2*x[1424] - 3*x[1425] - 5*x[1426] + x[1427] == 0)
    m.Equation(4*x[1028] + 3*x[1050] + x[1144] + 5*x[1315] + 3*x[1320] + 2*x[1358] + 2*x[1359] - x[1427] - 2*x[1428]
        - 2*x[1429] - 5*x[1430] + x[1431] == 0)
    m.Equation(4*x[1034] + 3*x[1057] + x[1156] + 5*x[1323] + 3*x[1328] + 2*x[1366] + 2*x[1367] - x[1431] - 2*x[1432]
        - 2*x[1433] - 5*x[1434] + x[1435] == 0)
    m.Equation(4*x[1040] + 3*x[1063] + x[1168] + 5*x[1331] + 3*x[1336] + x[1347] + 2*x[1374] + 2*x[1375] - x[1435]
        - 2*x[1436] - 2*x[1437] - 5*x[1438] + x[1439] == 0)
    m.Equation(4*x[1047] + 3*x[1069] + 5*x[1339] + 3*x[1344] + x[1355] + 2*x[1381] + 2*x[1382] - x[1439] - 2*x[1440]
        - 2*x[1441] - 5*x[1442] + x[1443] == 0)
    m.Equation(4*x[1054] + 3*x[1076] + 5*x[1222] + 5*x[1348] + 3*x[1352] + x[1363] + 2*x[1387] + 2*x[1388] - x[1443]
        - 2*x[1444] - 2*x[1445] + x[1446] == 0)
    m.Equation(4*x[1060] + 3*x[1083] + 5*x[1235] + 5*x[1356] + 3*x[1360] + x[1371] + 2*x[1393] + 2*x[1394] - x[1446]
        - 2*x[1447] - 2*x[1448] + x[1449] == 0)
    m.Equation(4*x[1066] + 3*x[1092] + 5*x[1248] + 5*x[1364] + 3*x[1368] + x[1378] + 2*x[1398] + 2*x[1399] - x[1449]
        - 2*x[1450] - 2*x[1451] + x[1452] == 0)
    m.Equation(4*x[1073] + 3*x[1101] + 5*x[1259] + 5*x[1372] + 3*x[1376] + x[1384] + 2*x[1403] + 2*x[1404] - x[1452]
        - 2*x[1453] - 2*x[1454] + x[1455] == 0)
    m.Equation(4*x[1080] + 3*x[1112] + 5*x[1269] + 5*x[1379] + 3*x[1383] + x[1390] + 2*x[1408] + 2*x[1409] - x[1455]
        - 2*x[1456] + x[1457] == 0)
    m.Equation(4*x[1088] + 3*x[1123] + 5*x[1278] + 5*x[1385] + 3*x[1389] + 2*x[1413] + 2*x[1414] - x[1457] - 2*x[1458]
        + x[1459] == 0)
    m.Equation(4*x[1097] + 3*x[1135] + 5*x[1287] + 5*x[1391] + 3*x[1395] + 2*x[1418] + 2*x[1419] - x[1459] - 2*x[1460]
        + x[1461] == 0)
    m.Equation(4*x[1108] + 3*x[1147] + 5*x[1296] + 5*x[1396] + 3*x[1400] + 2*x[1423] + 2*x[1424] - x[1461] - 2*x[1462]
        + x[1463] == 0)
    m.Equation(4*x[1119] + 3*x[1159] + 5*x[1305] + 5*x[1401] + 3*x[1405] + 2*x[1428] + 2*x[1429] - x[1463] + x[1464] == 0)
    m.Equation(4*x[1131] + 3*x[1171] + 5*x[1313] + 5*x[1406] + 3*x[1410] + 2*x[1432] + 2*x[1433] - x[1464] + x[1465] == 0)
    m.Equation(4*x[1143] + 3*x[1182] + 5*x[1321] + 5*x[1411] + 3*x[1415] + 2*x[1436] + 2*x[1437] - x[1465] + x[1466] == 0)
    m.Equation(4*x[1155] + 3*x[1193] + 5*x[1329] + 5*x[1416] + 3*x[1420] + 2*x[1440] + 2*x[1441] - x[1466] + x[1467] == 0)
    m.Equation(4*x[1167] + 3*x[1204] + 5*x[1337] + 5*x[1421] + 3*x[1425] + 2*x[1444] + 2*x[1445] - x[1467] + x[1468] == 0)
    m.Equation(4*x[1179] + 3*x[1216] + 5*x[1345] + 5*x[1426] + 2*x[1447] + 2*x[1448] - x[1468] + x[1469] == 0)
    m.Equation(4*x[1190] + 3*x[1229] + 5*x[1353] + 5*x[1430] + 2*x[1450] + 2*x[1451] - x[1469] + x[1470] == 0)
    m.Equation(4*x[1201] + 3*x[1242] + 5*x[1361] + 5*x[1434] + 2*x[1453] + 2*x[1454] - x[1470] + x[1471] == 0)
    m.Equation(4*x[1213] + 5*x[1369] + 5*x[1438] + 2*x[1456] - x[1471] + x[1472] == 0)
    m.Equation(4*x[1226] + 5*x[1442] + 2*x[1458] - x[1472] + x[1473] == 0)
    m.Equation(4*x[1239] + 2*x[1460] - x[1473] + x[1474] == 0)
    m.Equation(2*x[1462] - x[1474] + x[1475] == 0)
    m.Equation(x[1476] - x[1475] == 0)
    m.Equation(x[1477] - x[1476] == 0)
    m.Equation(x[1478] - x[1477] == 0)
    m.Equation(x[1479] - x[1478] == 0)
    m.Equation(x[1480] - x[1479] == 0)
    m.Equation(x[1481] - x[1480] == 0)
    m.Equation(x[1482] - x[1481] == 0)
    m.Equation(x[1483] - x[1482] == 0)
    m.Equation(x[1484] - x[1483] == 0)
    m.Equation(x[1485] - x[1484] == 0)
    m.Equation(x[1486] - 2*x[5] - 3*x[8] - 4*x[11] - 5*x[14] - 6*x[18] - 7*x[23] - 8*x[28] - 9*x[33] - 10*x[38]
        - 11*x[43] - 12*x[48] - 13*x[55] - 14*x[63] - 15*x[71] - 16*x[79] - 17*x[88] - 18*x[98]
        - 19*x[109] - 20*x[120] - 21*x[131] == 0)
    m.Equation(x[1487] - 33*x[246] - 34*x[255] - 35*x[264] - 36*x[273] - 37*x[283] - 38*x[293] - 39*x[303] - 40*x[313]
        - 41*x[324] - 42*x[335] - 43*x[346] - 44*x[356] - 45*x[365] - 46*x[374] - 47*x[382] - 48*x[390]
        - 49*x[398] - 50*x[406] - 51*x[414] - 52*x[421] - 53*x[428] - 54*x[434] - 55*x[440] - 56*x[446]
        - 57*x[452] - 58*x[458] - 59*x[465] - 60*x[472] - 61*x[480] - 62*x[488] - 63*x[497] - 64*x[506]
        - 65*x[514] - 66*x[522] - 67*x[530] - 68*x[538] - 69*x[546] - 70*x[555] - 71*x[564] - 72*x[573]
        - 73*x[582] == 0)
    m.Equation(x[1488] - 25*x[171] - 26*x[181] - 27*x[191] - 28*x[201] - 29*x[210] - 30*x[219] - 31*x[228] - 32*x[237]
        - 33*x[245] - 34*x[254] - 35*x[263] - 36*x[272] - 37*x[282] - 38*x[292] - 39*x[302] - 40*x[312]
        - 41*x[323] - 42*x[334] - 43*x[345] == 0)
    m.Equation(x[1489] - 121*x[1041] - 122*x[1048] - 123*x[1055] - 124*x[1061] - 125*x[1067] - 126*x[1074]
        - 127*x[1081] - 128*x[1089] - 129*x[1098] - 130*x[1109] - 131*x[1120] - 132*x[1132] - 133*x[1144]
        - 134*x[1156] - 135*x[1168] == 0)
    m.Equation(x[1490] - 85*x[685] - 86*x[695] - 87*x[705] - 88*x[714] - 89*x[724] - 90*x[734] - 91*x[745] - 92*x[756]
        - 93*x[767] - 94*x[778] - 95*x[789] - 96*x[799] - 97*x[809] - 98*x[819] - 99*x[829] - 100*x[839]
        - 101*x[849] - 102*x[860] - 103*x[870] - 104*x[880] - 105*x[892] - 106*x[904] - 107*x[915]
        - 108*x[926] - 109*x[937] - 110*x[947] - 111*x[958] - 112*x[969] - 113*x[981] - 114*x[991]
        - 115*x[1000] == 0)
    m.Equation(x[1491] - 113*x[980] - 114*x[990] - 115*x[999] - 116*x[1008] - 117*x[1015] - 118*x[1022] - 119*x[1028]
        - 120*x[1034] - 121*x[1040] - 122*x[1047] - 123*x[1054] - 124*x[1060] - 125*x[1066] - 126*x[1073]
        - 127*x[1080] - 128*x[1088] - 129*x[1097] - 130*x[1108] - 131*x[1119] - 132*x[1131] - 133*x[1143]
        - 134*x[1155] - 135*x[1167] - 136*x[1179] - 137*x[1190] - 138*x[1201] - 139*x[1213] - 140*x[1226]
        - 141*x[1239] == 0)
    m.Equation(x[1492] - 84*x[676] - 85*x[684] - 86*x[694] - 87*x[704] - 88*x[713] - 89*x[723] - 90*x[733] - 91*x[744]
        - 92*x[755] - 93*x[766] - 94*x[777] - 95*x[788] - 96*x[798] - 97*x[808] - 98*x[818] - 99*x[828]
        - 100*x[838] - 101*x[848] - 102*x[859] == 0)
    m.Equation(x[1493] - 37*x[281] - 38*x[291] - 39*x[301] - 40*x[311] - 41*x[322] - 42*x[333] - 43*x[344] - 44*x[355]
        - 45*x[364] - 46*x[373] - 47*x[381] - 48*x[389] - 49*x[397] - 50*x[405] - 51*x[413] == 0)
    m.Equation(x[1494] - 98*x[817] - 99*x[827] - 100*x[837] - 101*x[847] - 102*x[858] - 103*x[869] - 104*x[879]
        - 105*x[891] - 106*x[903] - 107*x[914] - 108*x[925] - 109*x[936] - 110*x[946] - 111*x[957]
        - 112*x[968] - 113*x[979] - 114*x[989] - 115*x[998] - 116*x[1007] == 0)
    m.Equation(x[1495] - 78*x[621] - 79*x[630] - 80*x[639] - 81*x[648] - 82*x[657] - 83*x[666] - 84*x[675] - 85*x[683]
        - 86*x[693] - 87*x[703] - 88*x[712] - 89*x[722] - 90*x[732] - 91*x[743] - 92*x[754] - 93*x[765]
        - 94*x[776] - 95*x[787] - 96*x[797] - 97*x[807] - 98*x[816] - 99*x[826] - 100*x[836] - 101*x[846]
        - 102*x[857] - 103*x[868] - 104*x[878] - 105*x[890] - 106*x[902] == 0)
    m.Equation(x[1496] - 105*x[889] - 106*x[901] - 107*x[913] - 108*x[924] - 109*x[935] - 110*x[945] - 111*x[956]
        - 112*x[967] - 113*x[978] - 114*x[988] == 0)
    m.Equation(x[1497] - 59*x[464] - 60*x[471] - 61*x[479] - 62*x[487] - 63*x[496] - 64*x[505] - 65*x[513] - 66*x[521]
        - 67*x[529] - 68*x[537] - 69*x[545] - 70*x[554] - 71*x[563] - 72*x[572] - 73*x[581] - 74*x[590]
        - 75*x[598] - 76*x[606] - 77*x[613] - 78*x[620] - 79*x[629] - 80*x[638] - 81*x[647] - 82*x[656]
        - 83*x[665] - 84*x[674] == 0)
    m.Equation(x[1498] - 86*x[692] - 87*x[702] - 88*x[711] - 89*x[721] - 90*x[731] - 91*x[742] - 92*x[753] - 93*x[764]
        - 94*x[775] - 95*x[786] - 96*x[796] - 97*x[806] - 98*x[815] - 99*x[825] - 100*x[835] - 101*x[845]
        - 102*x[856] - 103*x[867] - 104*x[877] - 105*x[888] - 106*x[900] - 107*x[912] - 108*x[923]
        - 109*x[934] - 110*x[944] - 111*x[955] - 112*x[966] - 113*x[977] == 0)
    m.Equation(x[1499] - x[2] - 2*x[4] - 3*x[7] - 4*x[10] - 5*x[13] - 6*x[17] - 7*x[22] - 8*x[27] - 9*x[32] - 10*x[37]
        - 11*x[42] - 12*x[47] - 13*x[54] - 14*x[62] - 15*x[70] - 16*x[78] - 17*x[87] - 18*x[97]
        - 19*x[108] - 20*x[119] - 21*x[130] - 22*x[141] - 23*x[151] - 24*x[161] == 0)
    m.Equation(x[1500] - 126*x[1072] - 127*x[1079] - 128*x[1087] - 129*x[1096] - 130*x[1107] - 131*x[1118]
        - 132*x[1130] - 133*x[1142] - 134*x[1154] - 135*x[1166] - 136*x[1178] - 137*x[1189] - 138*x[1200]
        - 139*x[1212] - 140*x[1225] - 141*x[1238] - 142*x[1251] - 143*x[1262] - 144*x[1271] - 145*x[1280]
        - 146*x[1289] - 147*x[1298] - 148*x[1307] - 149*x[1315] - 150*x[1323] - 151*x[1331] - 152*x[1339]
        - 153*x[1348] - 154*x[1356] - 155*x[1364] - 156*x[1372] - 157*x[1379] - 158*x[1385] - 159*x[1391]
        - 160*x[1396] - 161*x[1401] - 162*x[1406] - 163*x[1411] - 164*x[1416] - 165*x[1421] - 166*x[1426]
        - 167*x[1430] - 168*x[1434] - 169*x[1438] - 170*x[1442] == 0)
    m.Equation(x[1501] - 70*x[553] - 71*x[562] - 72*x[571] - 73*x[580] - 74*x[589] - 75*x[597] - 76*x[605] - 77*x[612]
        - 78*x[619] - 79*x[628] - 80*x[637] - 81*x[646] - 82*x[655] - 83*x[664] - 84*x[673] - 85*x[682]
        - 86*x[691] - 87*x[701] - 88*x[710] - 89*x[720] - 90*x[730] - 91*x[741] - 92*x[752] - 93*x[763]
        - 94*x[774] - 95*x[785] - 96*x[795] - 97*x[805] - 98*x[814] - 99*x[824] - 100*x[834] - 101*x[844]
        - 102*x[855] - 103*x[866] - 104*x[876] - 105*x[887] - 106*x[899] - 107*x[911] - 108*x[922]
        - 109*x[933] - 110*x[943] - 111*x[954] - 112*x[965] - 113*x[976] - 114*x[987] - 115*x[997]
        - 116*x[1006] - 117*x[1014] - 118*x[1021] == 0)
    m.Equation(x[1502] - 153*x[1347] - 154*x[1355] - 155*x[1363] - 156*x[1371] - 157*x[1378] - 158*x[1384]
        - 159*x[1390] == 0)
    m.Equation(x[1503] - 102*x[854] - 103*x[865] - 104*x[875] - 105*x[886] - 106*x[898] - 107*x[910] - 108*x[921]
        - 109*x[932] - 110*x[942] - 111*x[953] - 112*x[964] - 113*x[975] - 114*x[986] - 115*x[996]
        - 116*x[1005] - 117*x[1013] - 118*x[1020] - 119*x[1027] - 120*x[1033] - 121*x[1039] - 122*x[1046]
        - 123*x[1053] - 124*x[1059] - 125*x[1065] - 126*x[1071] - 127*x[1078] - 128*x[1086] - 129*x[1095]
        - 130*x[1106] - 131*x[1117] - 132*x[1129] - 133*x[1141] - 134*x[1153] - 135*x[1165] - 136*x[1177]
        - 137*x[1188] - 138*x[1199] - 139*x[1211] - 140*x[1224] - 141*x[1237] - 142*x[1250] - 143*x[1261] == 0)
    m.Equation(x[1504] - 139*x[1210] - 140*x[1223] - 141*x[1236] - 142*x[1249] - 143*x[1260] - 144*x[1270]
        - 145*x[1279] - 146*x[1288] - 147*x[1297] - 148*x[1306] - 149*x[1314] - 150*x[1322] - 151*x[1330]
        - 152*x[1338] - 153*x[1346] - 154*x[1354] - 155*x[1362] - 156*x[1370] - 157*x[1377] == 0)
    m.Equation(x[1505] - 140*x[1222] - 141*x[1235] - 142*x[1248] - 143*x[1259] - 144*x[1269] - 145*x[1278]
        - 146*x[1287] - 147*x[1296] - 148*x[1305] - 149*x[1313] - 150*x[1321] - 151*x[1329] - 152*x[1337]
        - 153*x[1345] - 154*x[1353] - 155*x[1361] - 156*x[1369] == 0)
    m.Equation(x[1506] - 123*x[1052] - 124*x[1058] - 125*x[1064] - 126*x[1070] - 127*x[1077] - 128*x[1085]
        - 129*x[1094] - 130*x[1105] - 131*x[1116] - 132*x[1128] - 133*x[1140] - 134*x[1152] - 135*x[1164]
        - 136*x[1176] - 137*x[1187] - 138*x[1198] - 139*x[1209] - 140*x[1221] - 141*x[1234] - 142*x[1247]
        - 143*x[1258] - 144*x[1268] - 145*x[1277] - 146*x[1286] - 147*x[1295] - 148*x[1304] == 0)
    m.Equation(x[1507] - 148*x[1303] - 149*x[1312] - 150*x[1320] - 151*x[1328] - 152*x[1336] - 153*x[1344]
        - 154*x[1352] - 155*x[1360] - 156*x[1368] - 157*x[1376] - 158*x[1383] - 159*x[1389] - 160*x[1395]
        - 161*x[1400] - 162*x[1405] - 163*x[1410] - 164*x[1415] - 165*x[1420] - 166*x[1425] == 0)
    m.Equation(x[1508] - 128*x[1084] - 129*x[1093] - 130*x[1104] - 131*x[1115] - 132*x[1127] - 133*x[1139]
        - 134*x[1151] - 135*x[1163] - 136*x[1175] - 137*x[1186] - 138*x[1197] - 139*x[1208] - 140*x[1220]
        - 141*x[1233] - 142*x[1246] - 143*x[1257] - 144*x[1267] - 145*x[1276] - 146*x[1285] - 147*x[1294] == 0)
    m.Equation(x[1509] - 130*x[1103] - 131*x[1114] - 132*x[1126] - 133*x[1138] - 134*x[1150] - 135*x[1162]
        - 136*x[1174] - 137*x[1185] - 138*x[1196] - 139*x[1207] - 140*x[1219] - 141*x[1232] - 142*x[1245]
        - 143*x[1256] - 144*x[1266] - 145*x[1275] - 146*x[1284] - 147*x[1293] - 148*x[1302] - 149*x[1311]
        - 150*x[1319] - 151*x[1327] - 152*x[1335] - 153*x[1343] == 0)
    m.Equation(x[1510] - 7*x[21] - 8*x[26] - 9*x[31] - 10*x[36] - 11*x[41] - 12*x[46] - 13*x[53] - 14*x[61] - 15*x[69]
        - 16*x[77] - 17*x[86] - 18*x[96] - 19*x[107] - 20*x[118] - 21*x[129] - 22*x[140] - 23*x[150]
        - 24*x[160] - 25*x[170] - 26*x[180] == 0)
    m.Equation(x[1511] - 27*x[190] - 28*x[200] - 29*x[209] - 30*x[218] - 31*x[227] - 32*x[236] - 33*x[244] - 34*x[253]
        - 35*x[262] - 36*x[271] - 37*x[280] - 38*x[290] - 39*x[300] - 40*x[310] - 41*x[321] - 42*x[332]
        - 43*x[343] - 44*x[354] - 45*x[363] - 46*x[372] - 47*x[380] - 48*x[388] - 49*x[396] - 50*x[404]
        - 51*x[412] - 52*x[420] - 53*x[427] - 54*x[433] - 55*x[439] - 56*x[445] - 57*x[451] - 58*x[457]
        - 59*x[463] - 60*x[470] - 61*x[478] - 62*x[486] - 63*x[495] - 64*x[504] - 65*x[512] - 66*x[520]
        - 67*x[528] - 68*x[536] - 69*x[544] - 70*x[552] - 71*x[561] - 72*x[570] - 73*x[579] - 74*x[588]
        - 75*x[596] - 76*x[604] - 77*x[611] - 78*x[618] - 79*x[627] - 80*x[636] - 81*x[645] - 82*x[654]
        - 83*x[663] - 84*x[672] == 0)
    m.Equation(x[1512] - 61*x[477] - 62*x[485] - 63*x[494] - 64*x[503] - 65*x[511] - 66*x[519] - 67*x[527] - 68*x[535]
        - 69*x[543] - 70*x[551] - 71*x[560] - 72*x[569] - 73*x[578] - 74*x[587] - 75*x[595] - 76*x[603]
        - 77*x[610] - 78*x[617] - 79*x[626] - 80*x[635] - 81*x[644] - 82*x[653] - 83*x[662] - 84*x[671]
        - 85*x[681] - 86*x[690] - 87*x[700] == 0)
    m.Equation(x[1513] - 13*x[52] - 14*x[60] - 15*x[68] - 16*x[76] - 17*x[85] - 18*x[95] - 19*x[106] - 20*x[117]
        - 21*x[128] - 22*x[139] - 23*x[149] - 24*x[159] - 25*x[169] - 26*x[179] - 27*x[189] - 28*x[199]
        - 29*x[208] - 30*x[217] - 31*x[226] - 32*x[235] - 33*x[243] - 34*x[252] - 35*x[261] - 36*x[270]
        - 37*x[279] - 38*x[289] - 39*x[299] - 40*x[309] - 41*x[320] - 42*x[331] - 43*x[342] - 44*x[353]
        - 45*x[362] == 0)
    m.Equation(x[1514] - 79*x[625] - 80*x[634] - 81*x[643] - 82*x[652] - 83*x[661] - 84*x[670] - 85*x[680] - 86*x[689]
        - 87*x[699] - 88*x[709] - 89*x[719] - 90*x[729] - 91*x[740] - 92*x[751] - 93*x[762] - 94*x[773]
        - 95*x[784] - 96*x[794] - 97*x[804] == 0)
    m.Equation(x[1515] - 27*x[188] - 28*x[198] - 29*x[207] - 30*x[216] - 31*x[225] - 32*x[234] - 33*x[242] - 34*x[251]
        - 35*x[260] - 36*x[269] - 37*x[278] - 38*x[288] - 39*x[298] - 40*x[308] - 41*x[319] - 42*x[330]
        - 43*x[341] - 44*x[352] == 0)
    m.Equation(x[1516] - 19*x[105] - 20*x[116] - 21*x[127] - 22*x[138] - 23*x[148] - 24*x[158] - 25*x[168] - 26*x[178]
        - 27*x[187] - 28*x[197] - 29*x[206] - 30*x[215] - 31*x[224] - 32*x[233] - 33*x[241] - 34*x[250]
        - 35*x[259] - 36*x[268] - 37*x[277] == 0)
    m.Equation(x[1517] - 38*x[287] - 39*x[297] - 40*x[307] - 41*x[318] - 42*x[329] - 43*x[340] - 44*x[351] - 45*x[361]
        - 46*x[371] - 47*x[379] - 48*x[387] - 49*x[395] - 50*x[403] - 51*x[411] - 52*x[419] - 53*x[426]
        - 54*x[432] - 55*x[438] - 56*x[444] - 57*x[450] - 58*x[456] - 59*x[462] - 60*x[469] - 61*x[476]
        - 62*x[484] - 63*x[493] - 64*x[502] == 0)
    m.Equation(x[1518] - 63*x[492] - 64*x[501] - 65*x[510] - 66*x[518] - 67*x[526] - 68*x[534] - 69*x[542] - 70*x[550]
        - 71*x[559] - 72*x[568] - 73*x[577] - 74*x[586] - 75*x[594] - 76*x[602] - 77*x[609] - 78*x[616]
        - 79*x[624] - 80*x[633] - 81*x[642] - 82*x[651] - 83*x[660] - 84*x[669] - 85*x[679] - 86*x[688]
        - 87*x[698] - 88*x[708] - 89*x[718] - 90*x[728] - 91*x[739] - 92*x[750] - 93*x[761] - 94*x[772]
        - 95*x[783] == 0)
    m.Equation(x[1519] - 130*x[1102] - 131*x[1113] - 132*x[1125] - 133*x[1137] - 134*x[1149] - 135*x[1161]
        - 136*x[1173] - 137*x[1184] - 138*x[1195] - 139*x[1206] - 140*x[1218] - 141*x[1231] - 142*x[1244]
        - 143*x[1255] - 144*x[1265] - 145*x[1274] - 146*x[1283] - 147*x[1292] - 148*x[1301] - 149*x[1310]
        - 150*x[1318] - 151*x[1326] - 152*x[1334] - 153*x[1342] - 154*x[1351] - 155*x[1359] - 156*x[1367]
        - 157*x[1375] - 158*x[1382] - 159*x[1388] - 160*x[1394] - 161*x[1399] - 162*x[1404] - 163*x[1409]
        - 164*x[1414] - 165*x[1419] - 166*x[1424] - 167*x[1429] - 168*x[1433] - 169*x[1437] - 170*x[1441]
        - 171*x[1445] - 172*x[1448] - 173*x[1451] - 174*x[1454] - 175*x[1456] - 176*x[1458] - 177*x[1460]
        - 178*x[1462] == 0)
    m.Equation(x[1520] - 97*x[803] - 98*x[813] - 99*x[823] - 100*x[833] - 101*x[843] - 102*x[853] - 103*x[864]
        - 104*x[874] - 105*x[885] - 106*x[897] - 107*x[909] - 108*x[920] - 109*x[931] == 0)
    m.Equation(x[1521] - 14*x[59] - 15*x[67] - 16*x[75] - 17*x[84] - 18*x[94] - 19*x[104] - 20*x[115] - 21*x[126]
        - 22*x[137] - 23*x[147] - 24*x[157] - 25*x[167] - 26*x[177] == 0)
    m.Equation(x[1522] - 89*x[717] - 90*x[727] - 91*x[738] - 92*x[749] - 93*x[760] - 94*x[771] - 95*x[782] - 96*x[793] == 0)
    m.Equation(x[1523] - 132*x[1124] - 133*x[1136] - 134*x[1148] - 135*x[1160] - 136*x[1172] - 137*x[1183]
        - 138*x[1194] - 139*x[1205] - 140*x[1217] - 141*x[1230] - 142*x[1243] - 143*x[1254] == 0)
    m.Equation(x[1524] - 18*x[93] - 19*x[103] - 20*x[114] - 21*x[125] - 22*x[136] - 23*x[146] - 24*x[156] - 25*x[166]
        - 26*x[176] - 27*x[186] - 28*x[196] - 29*x[205] - 30*x[214] - 31*x[223] - 32*x[232] - 33*x[240]
        - 34*x[249] - 35*x[258] - 36*x[267] - 37*x[276] - 38*x[286] - 39*x[296] - 40*x[306] - 41*x[317]
        - 42*x[328] - 43*x[339] - 44*x[350] - 45*x[360] - 46*x[370] - 47*x[378] - 48*x[386] - 49*x[394]
        - 50*x[402] - 51*x[410] - 52*x[418] - 53*x[425] == 0)
    m.Equation(x[1525] - 6*x[16] - 7*x[20] - 8*x[25] - 9*x[30] - 10*x[35] - 11*x[40] - 12*x[45] - 13*x[51] - 14*x[58]
        - 15*x[66] - 16*x[74] - 17*x[83] - 18*x[92] - 19*x[102] - 20*x[113] - 21*x[124] - 22*x[135]
        - 23*x[145] - 24*x[155] - 25*x[165] - 26*x[175] - 27*x[185] - 28*x[195] - 29*x[204] - 30*x[213]
        - 31*x[222] - 32*x[231] == 0)
    m.Equation(x[1526] - 105*x[884] - 106*x[896] - 107*x[908] - 108*x[919] - 109*x[930] - 110*x[941] - 111*x[952]
        - 112*x[963] - 113*x[974] - 114*x[985] - 115*x[995] - 116*x[1004] - 117*x[1012] - 118*x[1019]
        - 119*x[1026] - 120*x[1032] - 121*x[1038] - 122*x[1045] == 0)
    m.Equation(x[1527] - 97*x[802] - 98*x[812] - 99*x[822] - 100*x[832] - 101*x[842] - 102*x[852] - 103*x[863]
        - 104*x[873] - 105*x[883] - 106*x[895] - 107*x[907] - 108*x[918] - 109*x[929] - 110*x[940]
        - 111*x[951] - 112*x[962] - 113*x[973] == 0)
    m.Equation(x[1528] - 17*x[82] - 18*x[91] - 19*x[101] - 20*x[112] - 21*x[123] - 22*x[134] - 23*x[144] - 24*x[154]
        - 25*x[164] - 26*x[174] - 27*x[184] - 28*x[194] - 29*x[203] - 30*x[212] - 31*x[221] - 32*x[230]
        - 33*x[239] - 34*x[248] - 35*x[257] - 36*x[266] - 37*x[275] - 38*x[285] - 39*x[295] - 40*x[305]
        - 41*x[316] - 42*x[327] - 43*x[338] - 44*x[349] - 45*x[359] - 46*x[369] == 0)
    m.Equation(x[1529] - 91*x[737] - 92*x[748] - 93*x[759] - 94*x[770] - 95*x[781] - 96*x[792] - 97*x[801] - 98*x[811]
        - 99*x[821] - 100*x[831] - 101*x[841] - 102*x[851] - 103*x[862] - 104*x[872] - 105*x[882]
        - 106*x[894] - 107*x[906] - 108*x[917] - 109*x[928] - 110*x[939] - 111*x[950] - 112*x[961]
        - 113*x[972] - 114*x[984] - 115*x[994] - 116*x[1003] - 117*x[1011] - 118*x[1018] - 119*x[1025]
        - 120*x[1031] - 121*x[1037] - 122*x[1044] - 123*x[1051] == 0)
    m.Equation(x[1530] - 46*x[368] - 47*x[377] - 48*x[385] - 49*x[393] - 50*x[401] - 51*x[409] - 52*x[417] - 53*x[424]
        - 54*x[431] - 55*x[437] - 56*x[443] - 57*x[449] - 58*x[455] - 59*x[461] - 60*x[468] - 61*x[475]
        - 62*x[483] - 63*x[491] - 64*x[500] - 65*x[509] - 66*x[517] - 67*x[525] - 68*x[533] - 69*x[541]
        - 70*x[549] - 71*x[558] - 72*x[567] - 73*x[576] - 74*x[585] - 75*x[593] - 76*x[601] == 0)
    m.Equation(x[1531] - 41*x[315] - 42*x[326] - 43*x[337] - 44*x[348] - 45*x[358] - 46*x[367] - 47*x[376] - 48*x[384]
        - 49*x[392] - 50*x[400] - 51*x[408] - 52*x[416] - 53*x[423] - 54*x[430] - 55*x[436] - 56*x[442]
        - 57*x[448] - 58*x[454] - 59*x[460] - 60*x[467] - 61*x[474] - 62*x[482] - 63*x[490] - 64*x[499]
        - 65*x[508] - 66*x[516] == 0)
    m.Equation(x[1532] - 67*x[524] - 68*x[532] - 69*x[540] - 70*x[548] - 71*x[557] - 72*x[566] - 73*x[575] - 74*x[584]
        - 75*x[592] - 76*x[600] - 77*x[608] - 78*x[615] - 79*x[623] - 80*x[632] - 81*x[641] - 82*x[650]
        - 83*x[659] - 84*x[668] - 85*x[678] - 86*x[687] - 87*x[697] - 88*x[707] - 89*x[716] - 90*x[726]
        - 91*x[736] - 92*x[747] - 93*x[758] - 94*x[769] - 95*x[780] - 96*x[791] == 0)
    m.Equation(x[1533] - 111*x[949] - 112*x[960] - 113*x[971] - 114*x[983] - 115*x[993] - 116*x[1002] - 117*x[1010]
        - 118*x[1017] - 119*x[1024] - 120*x[1030] - 121*x[1036] - 122*x[1043] - 123*x[1050] - 124*x[1057]
        - 125*x[1063] - 126*x[1069] - 127*x[1076] - 128*x[1083] - 129*x[1092] - 130*x[1101] - 131*x[1112]
        - 132*x[1123] - 133*x[1135] - 134*x[1147] - 135*x[1159] - 136*x[1171] - 137*x[1182] - 138*x[1193]
        - 139*x[1204] - 140*x[1216] - 141*x[1229] - 142*x[1242] == 0)
    m.Equation(x[1534] - 129*x[1091] - 130*x[1100] - 131*x[1111] - 132*x[1122] - 133*x[1134] - 134*x[1146]
        - 135*x[1158] - 136*x[1170] - 137*x[1181] - 138*x[1192] - 139*x[1203] - 140*x[1215] - 141*x[1228]
        - 142*x[1241] - 143*x[1253] - 144*x[1264] - 145*x[1273] - 146*x[1282] - 147*x[1291] - 148*x[1300]
        - 149*x[1309] - 150*x[1317] - 151*x[1325] - 152*x[1333] - 153*x[1341] - 154*x[1350] - 155*x[1358]
        - 156*x[1366] - 157*x[1374] - 158*x[1381] - 159*x[1387] - 160*x[1393] - 161*x[1398] - 162*x[1403]
        - 163*x[1408] - 164*x[1413] - 165*x[1418] - 166*x[1423] - 167*x[1428] - 168*x[1432] - 169*x[1436]
        - 170*x[1440] - 171*x[1444] - 172*x[1447] - 173*x[1450] - 174*x[1453] == 0)
    m.Equation(x[1535] - 13*x[50] - 14*x[57] - 15*x[65] - 16*x[73] - 17*x[81] - 18*x[90] - 19*x[100] - 20*x[111]
        - 21*x[122] - 22*x[133] - 23*x[143] - 24*x[153] - 25*x[163] - 26*x[173] - 27*x[183] - 28*x[193] == 0)
    m.Equation(x[0] - x[1486] >= 4)
    m.Equation(x[0] - x[1487] >= 35)
    m.Equation(x[0] - x[1488] >= 31)
    m.Equation(x[0] - x[1489] >= 34)
    m.Equation(x[0] - x[1490] >= 27)
    m.Equation(x[0] - x[1491] >= 48)
    m.Equation(x[0] - x[1492] >= 17)
    m.Equation(x[0] - x[1493] >= 22)
    m.Equation(x[0] - x[1494] >= 37)
    m.Equation(x[0] - x[1495] >= 19)
    m.Equation(x[0] - x[1496] >= 17)
    m.Equation(x[0] - x[1497] >= 31)
    m.Equation(x[0] - x[1498] >= 42)
    m.Equation(x[0] - x[1499] >= 49)
    m.Equation(x[0] - x[1500] >= 18)
    m.Equation(x[0] - x[1501] >= 19)
    m.Equation(x[0] - x[1502] >= 16)
    m.Equation(x[0] - x[1503] >= 22)
    m.Equation(x[0] - x[1504] >= 8)
    m.Equation(x[0] - x[1505] >= 31)
    m.Equation(x[0] - x[1506] >= 12)
    m.Equation(x[0] - x[1507] >= 17)
    m.Equation(x[0] - x[1508] >= 10)
    m.Equation(x[0] - x[1509] >= 9)
    m.Equation(x[0] - x[1510] >= 28)
    m.Equation(x[0] - x[1511] >= 16)
    m.Equation(x[0] - x[1512] >= 30)
    m.Equation(x[0] - x[1513] >= 25)
    m.Equation(x[0] - x[1514] >= 44)
    m.Equation(x[0] - x[1515] >= 27)
    m.Equation(x[0] - x[1516] >= 40)
    m.Equation(x[0] - x[1517] >= 36)
    m.Equation(x[0] - x[1518] >= 12)
    m.Equation(x[0] - x[1519] >= 12)
    m.Equation(x[0] - x[1520] >= 34)
    m.Equation(x[0] - x[1521] >= 31)
    m.Equation(x[0] - x[1522] >= 17)
    m.Equation(x[0] - x[1523] >= 14)
    m.Equation(x[0] - x[1524] >= 21)
    m.Equation(x[0] - x[1525] >= 28)
    m.Equation(x[0] - x[1526] >= 24)
    m.Equation(x[0] - x[1527] >= 14)
    m.Equation(x[0] - x[1528] >= 31)
    m.Equation(x[0] - x[1529] >= 29)
    m.Equation(x[0] - x[1530] >= 42)
    m.Equation(x[0] - x[1531] >= 44)
    m.Equation(x[0] - x[1532] >= 51)
    m.Equation(x[0] - x[1533] >= 44)
    m.Equation(x[0] - x[1534] >= 12)
    m.Equation(x[0] - x[1535] >= 44)
    m.Equation(x[5] + x[8] + x[11] + x[14] + x[18] + x[23] + x[28] + x[33] + x[38] + x[43] + x[48] + x[55] + x[63]
        + x[71] + x[79] + x[88] + x[98] + x[109] + x[120] + x[131] == 1)
    m.Equation(x[246] + x[255] + x[264] + x[273] + x[283] + x[293] + x[303] + x[313] + x[324] + x[335] + x[346]
        + x[356] + x[365] + x[374] + x[382] + x[390] + x[398] + x[406] + x[414] + x[421] + x[428] + x[434]
        + x[440] + x[446] + x[452] + x[458] + x[465] + x[472] + x[480] + x[488] + x[497] + x[506] + x[514]
        + x[522] + x[530] + x[538] + x[546] + x[555] + x[564] + x[573] + x[582] == 1)
    m.Equation(x[171] + x[181] + x[191] + x[201] + x[210] + x[219] + x[228] + x[237] + x[245] + x[254] + x[263]
        + x[272] + x[282] + x[292] + x[302] + x[312] + x[323] + x[334] + x[345] == 1)
    m.Equation(x[1041] + x[1048] + x[1055] + x[1061] + x[1067] + x[1074] + x[1081] + x[1089] + x[1098] + x[1109]
        + x[1120] + x[1132] + x[1144] + x[1156] + x[1168] == 1)
    m.Equation(x[685] + x[695] + x[705] + x[714] + x[724] + x[734] + x[745] + x[756] + x[767] + x[778] + x[789]
        + x[799] + x[809] + x[819] + x[829] + x[839] + x[849] + x[860] + x[870] + x[880] + x[892] + x[904]
        + x[915] + x[926] + x[937] + x[947] + x[958] + x[969] + x[981] + x[991] + x[1000] == 1)
    m.Equation(x[980] + x[990] + x[999] + x[1008] + x[1015] + x[1022] + x[1028] + x[1034] + x[1040] + x[1047]
        + x[1054] + x[1060] + x[1066] + x[1073] + x[1080] + x[1088] + x[1097] + x[1108] + x[1119]
        + x[1131] + x[1143] + x[1155] + x[1167] + x[1179] + x[1190] + x[1201] + x[1213] + x[1226]
        + x[1239] == 1)
    m.Equation(x[676] + x[684] + x[694] + x[704] + x[713] + x[723] + x[733] + x[744] + x[755] + x[766] + x[777]
        + x[788] + x[798] + x[808] + x[818] + x[828] + x[838] + x[848] + x[859] == 1)
    m.Equation(x[281] + x[291] + x[301] + x[311] + x[322] + x[333] + x[344] + x[355] + x[364] + x[373] + x[381]
        + x[389] + x[397] + x[405] + x[413] == 1)
    m.Equation(x[817] + x[827] + x[837] + x[847] + x[858] + x[869] + x[879] + x[891] + x[903] + x[914] + x[925]
        + x[936] + x[946] + x[957] + x[968] + x[979] + x[989] + x[998] + x[1007] == 1)
    m.Equation(x[621] + x[630] + x[639] + x[648] + x[657] + x[666] + x[675] + x[683] + x[693] + x[703] + x[712]
        + x[722] + x[732] + x[743] + x[754] + x[765] + x[776] + x[787] + x[797] + x[807] + x[816] + x[826]
        + x[836] + x[846] + x[857] + x[868] + x[878] + x[890] + x[902] == 1)
    m.Equation(x[889] + x[901] + x[913] + x[924] + x[935] + x[945] + x[956] + x[967] + x[978] + x[988] == 1)
    m.Equation(x[464] + x[471] + x[479] + x[487] + x[496] + x[505] + x[513] + x[521] + x[529] + x[537] + x[545]
        + x[554] + x[563] + x[572] + x[581] + x[590] + x[598] + x[606] + x[613] + x[620] + x[629] + x[638]
        + x[647] + x[656] + x[665] + x[674] == 1)
    m.Equation(x[692] + x[702] + x[711] + x[721] + x[731] + x[742] + x[753] + x[764] + x[775] + x[786] + x[796]
        + x[806] + x[815] + x[825] + x[835] + x[845] + x[856] + x[867] + x[877] + x[888] + x[900] + x[912]
        + x[923] + x[934] + x[944] + x[955] + x[966] + x[977] == 1)
    m.Equation(x[2] + x[4] + x[7] + x[10] + x[13] + x[17] + x[22] + x[27] + x[32] + x[37] + x[42] + x[47] + x[54]
        + x[62] + x[70] + x[78] + x[87] + x[97] + x[108] + x[119] + x[130] + x[141] + x[151] + x[161] == 1)
    m.Equation(x[1072] + x[1079] + x[1087] + x[1096] + x[1107] + x[1118] + x[1130] + x[1142] + x[1154] + x[1166]
        + x[1178] + x[1189] + x[1200] + x[1212] + x[1225] + x[1238] + x[1251] + x[1262] + x[1271]
        + x[1280] + x[1289] + x[1298] + x[1307] + x[1315] + x[1323] + x[1331] + x[1339] + x[1348]
        + x[1356] + x[1364] + x[1372] + x[1379] + x[1385] + x[1391] + x[1396] + x[1401] + x[1406]
        + x[1411] + x[1416] + x[1421] + x[1426] + x[1430] + x[1434] + x[1438] + x[1442] == 1)
    m.Equation(x[553] + x[562] + x[571] + x[580] + x[589] + x[597] + x[605] + x[612] + x[619] + x[628] + x[637]
        + x[646] + x[655] + x[664] + x[673] + x[682] + x[691] + x[701] + x[710] + x[720] + x[730] + x[741]
        + x[752] + x[763] + x[774] + x[785] + x[795] + x[805] + x[814] + x[824] + x[834] + x[844] + x[855]
        + x[866] + x[876] + x[887] + x[899] + x[911] + x[922] + x[933] + x[943] + x[954] + x[965] + x[976]
        + x[987] + x[997] + x[1006] + x[1014] + x[1021] == 1)
    m.Equation(x[1347] + x[1355] + x[1363] + x[1371] + x[1378] + x[1384] + x[1390] == 1)
    m.Equation(x[854] + x[865] + x[875] + x[886] + x[898] + x[910] + x[921] + x[932] + x[942] + x[953] + x[964]
        + x[975] + x[986] + x[996] + x[1005] + x[1013] + x[1020] + x[1027] + x[1033] + x[1039] + x[1046]
        + x[1053] + x[1059] + x[1065] + x[1071] + x[1078] + x[1086] + x[1095] + x[1106] + x[1117]
        + x[1129] + x[1141] + x[1153] + x[1165] + x[1177] + x[1188] + x[1199] + x[1211] + x[1224]
        + x[1237] + x[1250] + x[1261] == 1)
    m.Equation(x[1210] + x[1223] + x[1236] + x[1249] + x[1260] + x[1270] + x[1279] + x[1288] + x[1297] + x[1306]
        + x[1314] + x[1322] + x[1330] + x[1338] + x[1346] + x[1354] + x[1362] + x[1370] + x[1377] == 1)
    m.Equation(x[1222] + x[1235] + x[1248] + x[1259] + x[1269] + x[1278] + x[1287] + x[1296] + x[1305] + x[1313]
        + x[1321] + x[1329] + x[1337] + x[1345] + x[1353] + x[1361] + x[1369] == 1)
    m.Equation(x[1052] + x[1058] + x[1064] + x[1070] + x[1077] + x[1085] + x[1094] + x[1105] + x[1116] + x[1128]
        + x[1140] + x[1152] + x[1164] + x[1176] + x[1187] + x[1198] + x[1209] + x[1221] + x[1234]
        + x[1247] + x[1258] + x[1268] + x[1277] + x[1286] + x[1295] + x[1304] == 1)
    m.Equation(x[1303] + x[1312] + x[1320] + x[1328] + x[1336] + x[1344] + x[1352] + x[1360] + x[1368] + x[1376]
        + x[1383] + x[1389] + x[1395] + x[1400] + x[1405] + x[1410] + x[1415] + x[1420] + x[1425] == 1)
    m.Equation(x[1084] + x[1093] + x[1104] + x[1115] + x[1127] + x[1139] + x[1151] + x[1163] + x[1175] + x[1186]
        + x[1197] + x[1208] + x[1220] + x[1233] + x[1246] + x[1257] + x[1267] + x[1276] + x[1285]
        + x[1294] == 1)
    m.Equation(x[1103] + x[1114] + x[1126] + x[1138] + x[1150] + x[1162] + x[1174] + x[1185] + x[1196] + x[1207]
        + x[1219] + x[1232] + x[1245] + x[1256] + x[1266] + x[1275] + x[1284] + x[1293] + x[1302]
        + x[1311] + x[1319] + x[1327] + x[1335] + x[1343] == 1)
    m.Equation(x[21] + x[26] + x[31] + x[36] + x[41] + x[46] + x[53] + x[61] + x[69] + x[77] + x[86] + x[96] + x[107]
        + x[118] + x[129] + x[140] + x[150] + x[160] + x[170] + x[180] == 1)
    m.Equation(x[190] + x[200] + x[209] + x[218] + x[227] + x[236] + x[244] + x[253] + x[262] + x[271] + x[280]
        + x[290] + x[300] + x[310] + x[321] + x[332] + x[343] + x[354] + x[363] + x[372] + x[380] + x[388]
        + x[396] + x[404] + x[412] + x[420] + x[427] + x[433] + x[439] + x[445] + x[451] + x[457] + x[463]
        + x[470] + x[478] + x[486] + x[495] + x[504] + x[512] + x[520] + x[528] + x[536] + x[544] + x[552]
        + x[561] + x[570] + x[579] + x[588] + x[596] + x[604] + x[611] + x[618] + x[627] + x[636] + x[645]
        + x[654] + x[663] + x[672] == 1)
    m.Equation(x[477] + x[485] + x[494] + x[503] + x[511] + x[519] + x[527] + x[535] + x[543] + x[551] + x[560]
        + x[569] + x[578] + x[587] + x[595] + x[603] + x[610] + x[617] + x[626] + x[635] + x[644] + x[653]
        + x[662] + x[671] + x[681] + x[690] + x[700] == 1)
    m.Equation(x[52] + x[60] + x[68] + x[76] + x[85] + x[95] + x[106] + x[117] + x[128] + x[139] + x[149] + x[159]
        + x[169] + x[179] + x[189] + x[199] + x[208] + x[217] + x[226] + x[235] + x[243] + x[252] + x[261]
        + x[270] + x[279] + x[289] + x[299] + x[309] + x[320] + x[331] + x[342] + x[353] + x[362] == 1)
    m.Equation(x[625] + x[634] + x[643] + x[652] + x[661] + x[670] + x[680] + x[689] + x[699] + x[709] + x[719]
        + x[729] + x[740] + x[751] + x[762] + x[773] + x[784] + x[794] + x[804] == 1)
    m.Equation(x[188] + x[198] + x[207] + x[216] + x[225] + x[234] + x[242] + x[251] + x[260] + x[269] + x[278]
        + x[288] + x[298] + x[308] + x[319] + x[330] + x[341] + x[352] == 1)
    m.Equation(x[105] + x[116] + x[127] + x[138] + x[148] + x[158] + x[168] + x[178] + x[187] + x[197] + x[206]
        + x[215] + x[224] + x[233] + x[241] + x[250] + x[259] + x[268] + x[277] == 1)
    m.Equation(x[287] + x[297] + x[307] + x[318] + x[329] + x[340] + x[351] + x[361] + x[371] + x[379] + x[387]
        + x[395] + x[403] + x[411] + x[419] + x[426] + x[432] + x[438] + x[444] + x[450] + x[456] + x[462]
        + x[469] + x[476] + x[484] + x[493] + x[502] == 1)
    m.Equation(x[492] + x[501] + x[510] + x[518] + x[526] + x[534] + x[542] + x[550] + x[559] + x[568] + x[577]
        + x[586] + x[594] + x[602] + x[609] + x[616] + x[624] + x[633] + x[642] + x[651] + x[660] + x[669]
        + x[679] + x[688] + x[698] + x[708] + x[718] + x[728] + x[739] + x[750] + x[761] + x[772] + x[783] == 1)
    m.Equation(x[1102] + x[1113] + x[1125] + x[1137] + x[1149] + x[1161] + x[1173] + x[1184] + x[1195] + x[1206]
        + x[1218] + x[1231] + x[1244] + x[1255] + x[1265] + x[1274] + x[1283] + x[1292] + x[1301]
        + x[1310] + x[1318] + x[1326] + x[1334] + x[1342] + x[1351] + x[1359] + x[1367] + x[1375]
        + x[1382] + x[1388] + x[1394] + x[1399] + x[1404] + x[1409] + x[1414] + x[1419] + x[1424]
        + x[1429] + x[1433] + x[1437] + x[1441] + x[1445] + x[1448] + x[1451] + x[1454] + x[1456]
        + x[1458] + x[1460] + x[1462] == 1)
    m.Equation(x[803] + x[813] + x[823] + x[833] + x[843] + x[853] + x[864] + x[874] + x[885] + x[897] + x[909]
        + x[920] + x[931] == 1)
    m.Equation(x[59] + x[67] + x[75] + x[84] + x[94] + x[104] + x[115] + x[126] + x[137] + x[147] + x[157] + x[167]
        + x[177] == 1)
    m.Equation(x[717] + x[727] + x[738] + x[749] + x[760] + x[771] + x[782] + x[793] == 1)
    m.Equation(x[1124] + x[1136] + x[1148] + x[1160] + x[1172] + x[1183] + x[1194] + x[1205] + x[1217] + x[1230]
        + x[1243] + x[1254] == 1)
    m.Equation(x[93] + x[103] + x[114] + x[125] + x[136] + x[146] + x[156] + x[166] + x[176] + x[186] + x[196]
        + x[205] + x[214] + x[223] + x[232] + x[240] + x[249] + x[258] + x[267] + x[276] + x[286] + x[296]
        + x[306] + x[317] + x[328] + x[339] + x[350] + x[360] + x[370] + x[378] + x[386] + x[394] + x[402]
        + x[410] + x[418] + x[425] == 1)
    m.Equation(x[16] + x[20] + x[25] + x[30] + x[35] + x[40] + x[45] + x[51] + x[58] + x[66] + x[74] + x[83] + x[92]
        + x[102] + x[113] + x[124] + x[135] + x[145] + x[155] + x[165] + x[175] + x[185] + x[195] + x[204]
        + x[213] + x[222] + x[231] == 1)
    m.Equation(x[884] + x[896] + x[908] + x[919] + x[930] + x[941] + x[952] + x[963] + x[974] + x[985] + x[995]
        + x[1004] + x[1012] + x[1019] + x[1026] + x[1032] + x[1038] + x[1045] == 1)
    m.Equation(x[802] + x[812] + x[822] + x[832] + x[842] + x[852] + x[863] + x[873] + x[883] + x[895] + x[907]
        + x[918] + x[929] + x[940] + x[951] + x[962] + x[973] == 1)
    m.Equation(x[82] + x[91] + x[101] + x[112] + x[123] + x[134] + x[144] + x[154] + x[164] + x[174] + x[184] + x[194]
        + x[203] + x[212] + x[221] + x[230] + x[239] + x[248] + x[257] + x[266] + x[275] + x[285] + x[295]
        + x[305] + x[316] + x[327] + x[338] + x[349] + x[359] + x[369] == 1)
    m.Equation(x[737] + x[748] + x[759] + x[770] + x[781] + x[792] + x[801] + x[811] + x[821] + x[831] + x[841]
        + x[851] + x[862] + x[872] + x[882] + x[894] + x[906] + x[917] + x[928] + x[939] + x[950] + x[961]
        + x[972] + x[984] + x[994] + x[1003] + x[1011] + x[1018] + x[1025] + x[1031] + x[1037] + x[1044]
        + x[1051] == 1)
    m.Equation(x[368] + x[377] + x[385] + x[393] + x[401] + x[409] + x[417] + x[424] + x[431] + x[437] + x[443]
        + x[449] + x[455] + x[461] + x[468] + x[475] + x[483] + x[491] + x[500] + x[509] + x[517] + x[525]
        + x[533] + x[541] + x[549] + x[558] + x[567] + x[576] + x[585] + x[593] + x[601] == 1)
    m.Equation(x[315] + x[326] + x[337] + x[348] + x[358] + x[367] + x[376] + x[384] + x[392] + x[400] + x[408]
        + x[416] + x[423] + x[430] + x[436] + x[442] + x[448] + x[454] + x[460] + x[467] + x[474] + x[482]
        + x[490] + x[499] + x[508] + x[516] == 1)
    m.Equation(x[524] + x[532] + x[540] + x[548] + x[557] + x[566] + x[575] + x[584] + x[592] + x[600] + x[608]
        + x[615] + x[623] + x[632] + x[641] + x[650] + x[659] + x[668] + x[678] + x[687] + x[697] + x[707]
        + x[716] + x[726] + x[736] + x[747] + x[758] + x[769] + x[780] + x[791] == 1)
    m.Equation(x[949] + x[960] + x[971] + x[983] + x[993] + x[1002] + x[1010] + x[1017] + x[1024] + x[1030] + x[1036]
        + x[1043] + x[1050] + x[1057] + x[1063] + x[1069] + x[1076] + x[1083] + x[1092] + x[1101]
        + x[1112] + x[1123] + x[1135] + x[1147] + x[1159] + x[1171] + x[1182] + x[1193] + x[1204]
        + x[1216] + x[1229] + x[1242] == 1)
    m.Equation(x[1091] + x[1100] + x[1111] + x[1122] + x[1134] + x[1146] + x[1158] + x[1170] + x[1181] + x[1192]
        + x[1203] + x[1215] + x[1228] + x[1241] + x[1253] + x[1264] + x[1273] + x[1282] + x[1291]
        + x[1300] + x[1309] + x[1317] + x[1325] + x[1333] + x[1341] + x[1350] + x[1358] + x[1366]
        + x[1374] + x[1381] + x[1387] + x[1393] + x[1398] + x[1403] + x[1408] + x[1413] + x[1418]
        + x[1423] + x[1428] + x[1432] + x[1436] + x[1440] + x[1444] + x[1447] + x[1450] + x[1453] == 1)
    m.Equation(x[50] + x[57] + x[65] + x[73] + x[81] + x[90] + x[100] + x[111] + x[122] + x[133] + x[143] + x[153]
        + x[163] + x[173] + x[183] + x[193] == 1)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
