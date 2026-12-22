"""csched010

Set:          M3, MIPLIB 2017 collection, easy part
Application:  cumulative scheduling
Type:         MILP, minimize
Solver size:  1,808 variables (1457 integer), 351 equations, 50 slacks
Model:        1,758 variables, 351 constraints (301 equalities), 6,426 linear or quadratic nonzeros
Features:     mixed binary
Reference:    408.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       csched010.mps.gz
Also in:      M4/csched010
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=21))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=45))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=22))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=54))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=37))
    x.append(m.Var(0, lb=0, ub=22))
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=55))
    x.append(m.Var(0, lb=0, ub=23))
    x.append(m.Var(0, lb=0, ub=44))
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=17))
    x.append(m.Var(0, lb=0, ub=31))
    x.append(m.Var(0, lb=0, ub=28))
    x.append(m.Var(0, lb=0, ub=36))
    x.append(m.Var(0, lb=0, ub=28))
    x.append(m.Var(0, lb=0, ub=22))
    x.append(m.Var(0, lb=0, ub=9))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=13))
    x.append(m.Var(0, lb=0, ub=56))
    x.append(m.Var(0, lb=0, ub=13))
    x.append(m.Var(0, lb=0, ub=17))
    x.append(m.Var(0, lb=0, ub=21))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=14))
    x.append(m.Var(0, lb=0, ub=38))
    x.append(m.Var(0, lb=0, ub=53))
    x.append(m.Var(0, lb=0, ub=19))
    x.append(m.Var(0, lb=0, ub=11))
    x.append(m.Var(0, lb=0, ub=46))
    x.append(m.Var(0, lb=0, ub=13))
    x.append(m.Var(0, lb=0, ub=28))
    x.append(m.Var(0, lb=0, ub=38))
    x.append(m.Var(0, lb=0, ub=18))
    x.append(m.Var(0, lb=0, ub=13))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=56))
    x.append(m.Var(0, lb=0, ub=42))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=48))
    x.append(m.Var(0, lb=0, ub=19))
    x.append(m.Var(0, lb=0, ub=28))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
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
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0, ub=25) for _ in range(21)]
    x.append(m.Var(30, lb=30, ub=51))
    x.append(m.Var(71, lb=71, ub=89))
    x.append(m.Var(22, lb=22, ub=67))
    x.append(m.Var(17, lb=17, ub=42))
    x.append(m.Var(113, lb=113, ub=131))
    x.append(m.Var(24, lb=24, ub=46))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(40, lb=40, ub=94))
    x.append(m.Var(16, lb=16, ub=34))
    x.append(m.Var(68, lb=68, ub=105))
    x.append(m.Var(27, lb=27, ub=49))
    x.append(m.Var(69, lb=69, ub=84))
    x.append(m.Var(89, lb=89, ub=129))
    x.append(m.Var(54, lb=54, ub=72))
    x.append(m.Var(60, lb=60, ub=115))
    x.append(m.Var(94, lb=94, ub=117))
    x.append(m.Var(18, lb=18, ub=62))
    x.append(m.Var(92, lb=92, ub=107))
    x.append(m.Var(119, lb=119, ub=136))
    x.append(m.Var(0, lb=0, ub=31))
    x.append(m.Var(144, lb=144, ub=172))
    x.append(m.Var(24, lb=24, ub=60))
    x.append(m.Var(19, lb=19, ub=47))
    x.append(m.Var(134, lb=134, ub=156))
    x.append(m.Var(131, lb=131, ub=140))
    x.append(m.Var(24, lb=24, ub=54))
    x.append(m.Var(57, lb=57, ub=70))
    x.append(m.Var(28, lb=28, ub=84))
    x.append(m.Var(128, lb=128, ub=141))
    x.append(m.Var(22, lb=22, ub=39))
    x.append(m.Var(104, lb=104, ub=125))
    x.append(m.Var(81, lb=81, ub=93))
    x.append(m.Var(57, lb=57, ub=71))
    x.append(m.Var(64, lb=64, ub=102))
    x.append(m.Var(23, lb=23, ub=76))
    x.append(m.Var(85, lb=85, ub=104))
    x.append(m.Var(149, lb=149, ub=160))
    x.append(m.Var(71, lb=71, ub=117))
    x.append(m.Var(152, lb=152, ub=165))
    x.append(m.Var(71, lb=71, ub=99))
    x.append(m.Var(62, lb=62, ub=100))
    x.append(m.Var(102, lb=102, ub=120))
    x.append(m.Var(74, lb=74, ub=87))
    x.append(m.Var(140, lb=140, ub=180))
    x.append(m.Var(7, lb=7, ub=63))
    x.append(m.Var(90, lb=90, ub=132))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(39, lb=39, ub=87))
    x.append(m.Var(67, lb=67, ub=86))
    x.append(m.Var(65, lb=65, ub=93))
    m.Equation(x[53] - 5*x[50] - 3*x[51] - 4*x[52] == 0)
    m.Equation(x[57] - x[53] - 5*x[54] - 3*x[55] - 4*x[56] == 0)
    m.Equation(x[61] - x[57] - 5*x[58] - 3*x[59] - 4*x[60] == 0)
    m.Equation(x[65] - x[61] - 5*x[62] - 3*x[63] - 4*x[64] == 0)
    m.Equation(x[69] - x[65] - 5*x[66] - 3*x[67] - 4*x[68] == 0)
    m.Equation(x[73] - x[69] - 5*x[70] - 3*x[71] - 4*x[72] == 0)
    m.Equation(x[77] - x[73] - 5*x[74] - 3*x[75] - 4*x[76] == 0)
    m.Equation(x[82] - x[77] - 5*x[78] - 3*x[79] - 3*x[80] - 4*x[81] == 0)
    m.Equation(x[87] - x[82] - 5*x[83] - 3*x[84] - 3*x[85] - 4*x[86] == 0)
    m.Equation(x[92] - x[87] - 5*x[88] - 3*x[89] - 3*x[90] - 4*x[91] == 0)
    m.Equation(x[97] - x[92] - 5*x[93] - 3*x[94] - 3*x[95] - 4*x[96] == 0)
    m.Equation(x[102] - x[97] - 5*x[98] - 3*x[99] - 3*x[100] - 4*x[101] == 0)
    m.Equation(3*x[51] - x[102] - 5*x[103] - 3*x[104] - 3*x[105] - 4*x[106] + x[107] == 0)
    m.Equation(3*x[55] - x[107] - 5*x[108] - 3*x[109] - 3*x[110] - 4*x[111] + x[112] == 0)
    m.Equation(3*x[59] - x[112] - 5*x[113] - 3*x[114] - 3*x[115] - 4*x[116] + x[117] == 0)
    m.Equation(3*x[63] - x[117] - 5*x[118] - 3*x[119] - 3*x[120] - 4*x[121] + x[122] == 0)
    m.Equation(3*x[67] - x[122] - 5*x[123] - 3*x[124] - 3*x[125] - 3*x[126] - 4*x[127] + x[128] == 0)
    m.Equation(3*x[71] - x[128] - 5*x[129] - 3*x[130] - 3*x[131] - 3*x[132] - 4*x[133] - x[134] + x[135] == 0)
    m.Equation(3*x[75] - x[135] - 5*x[136] - 3*x[137] - 3*x[138] - 5*x[139] - 3*x[140] - 4*x[141] - x[142] + x[143] == 0)
    m.Equation(3*x[80] - x[143] - 5*x[144] - 3*x[145] - 2*x[146] - 3*x[147] - 5*x[148] - 3*x[149] - 4*x[150] - x[151]
        + x[152] == 0)
    m.Equation(3*x[85] - x[152] - 5*x[153] - 3*x[154] - 2*x[155] - 3*x[156] - 5*x[157] - 3*x[158] - 4*x[159] - x[160]
        + x[161] == 0)
    m.Equation(3*x[90] - x[161] - 5*x[162] - 3*x[163] - 2*x[164] - 3*x[165] - 5*x[166] - 3*x[167] - x[168] + x[169] == 0)
    m.Equation(3*x[95] - x[169] - 5*x[170] - 3*x[171] - 5*x[172] - 2*x[173] - 3*x[174] - 5*x[175] - 3*x[176] - x[177]
        - 2*x[178] + x[179] == 0)
    m.Equation(3*x[79] + 3*x[100] - x[179] - 5*x[180] - 3*x[181] - 4*x[182] - 5*x[183] - 2*x[184] - 3*x[185]
        - 5*x[186] - 3*x[187] - x[188] - 2*x[189] + x[190] == 0)
    m.Equation(3*x[84] + 3*x[105] - x[190] - 5*x[191] - 3*x[192] - 4*x[193] - 5*x[194] - 4*x[195] - 2*x[196] - x[197]
        - 3*x[198] - 5*x[199] - 3*x[200] - 5*x[201] - x[202] - 2*x[203] + x[204] == 0)
    m.Equation(3*x[89] + 3*x[110] - x[204] - 5*x[205] - 3*x[206] - 4*x[207] - 5*x[208] - 4*x[209] - 2*x[210] - x[211]
        - 3*x[212] - 5*x[213] - 3*x[214] - 5*x[215] - x[216] - 2*x[217] + x[218] == 0)
    m.Equation(3*x[94] + 3*x[115] - x[218] - 5*x[219] - 3*x[220] - 4*x[221] - 5*x[222] - 4*x[223] - 2*x[224] - x[225]
        - 3*x[226] - 5*x[227] - 3*x[228] - 5*x[229] - x[230] - 2*x[231] + x[232] == 0)
    m.Equation(3*x[99] + 3*x[120] - x[232] - 5*x[233] - 3*x[234] - 4*x[235] - 5*x[236] - 4*x[237] - 2*x[238] - x[239]
        - 3*x[240] - 5*x[241] - 3*x[242] - 3*x[243] - 5*x[244] - x[245] - 2*x[246] + x[247] == 0)
    m.Equation(3*x[104] + 3*x[125] - x[247] - 5*x[248] - 3*x[249] - 4*x[250] - 5*x[251] - 5*x[252] - 4*x[253]
        - 2*x[254] - x[255] - 3*x[256] - 5*x[257] - 3*x[258] - 3*x[259] - 5*x[260] - x[261] - 2*x[262]
        + x[263] == 0)
    m.Equation(3*x[109] + 3*x[131] - x[263] - 5*x[264] - 3*x[265] - 4*x[266] - 5*x[267] - 5*x[268] - 4*x[269]
        - 2*x[270] - x[271] - 3*x[272] - 5*x[273] - 3*x[274] - 3*x[275] - 5*x[276] - x[277] - 2*x[278]
        + x[279] == 0)
    m.Equation(3*x[114] + 3*x[138] - x[279] - 5*x[280] - 3*x[281] - 4*x[282] - 5*x[283] - 5*x[284] - 4*x[285]
        - 2*x[286] - x[287] - 3*x[288] - 5*x[289] - 3*x[290] - 3*x[291] - 5*x[292] - x[293] - 2*x[294]
        - 5*x[295] + x[296] == 0)
    m.Equation(3*x[119] + 3*x[147] - x[296] - 5*x[297] - 3*x[298] - 4*x[299] - 5*x[300] - 5*x[301] - 4*x[302]
        - 2*x[303] - x[304] - 3*x[305] - 5*x[306] - 3*x[307] - 3*x[308] - 5*x[309] - x[310] - 2*x[311]
        - 5*x[312] + x[313] == 0)
    m.Equation(4*x[52] + 3*x[124] + 3*x[156] - x[313] - 5*x[314] - 3*x[315] - 4*x[316] - 5*x[317] - 5*x[318]
        - 4*x[319] - 2*x[320] - x[321] - 5*x[322] - 3*x[323] - 3*x[324] - 5*x[325] - x[326] - 2*x[327]
        - 5*x[328] + x[329] == 0)
    m.Equation(5*x[50] + 4*x[56] + 3*x[130] + 2*x[146] + 3*x[165] - x[329] - 5*x[330] - 3*x[331] - 4*x[332] - 5*x[333]
        - 5*x[334] - 4*x[335] - 2*x[336] - x[337] - 5*x[338] - 3*x[339] - 3*x[340] - 5*x[341] - x[342]
        - 2*x[343] - 5*x[344] + x[345] == 0)
    m.Equation(5*x[54] + 4*x[60] + 3*x[137] + 2*x[155] + 3*x[174] - x[345] - 5*x[346] - 3*x[347] - 4*x[348] - 5*x[349]
        - 5*x[350] - 4*x[351] - 2*x[352] - x[353] - 5*x[354] - 3*x[355] - 3*x[356] - 5*x[357] - x[358]
        - 2*x[359] - 5*x[360] + x[361] == 0)
    m.Equation(5*x[58] + 4*x[64] + 3*x[145] + 2*x[164] + 3*x[185] + 5*x[295] - x[361] - 5*x[362] - 3*x[363] - 4*x[364]
        - 5*x[365] - 5*x[366] - 4*x[367] - 2*x[368] - x[369] - 5*x[370] - 3*x[371] - 5*x[372] - x[373]
        - 2*x[374] - 5*x[375] + x[376] == 0)
    m.Equation(5*x[62] + 4*x[68] + 3*x[154] + 2*x[173] + 2*x[178] + 3*x[198] + 5*x[312] - x[376] - 5*x[377] - 3*x[378]
        - 4*x[379] - 5*x[380] - 5*x[381] - 4*x[382] - 2*x[383] - x[384] - 5*x[385] - 3*x[386] - 5*x[387]
        - x[388] - 2*x[389] - 5*x[390] + x[391] == 0)
    m.Equation(5*x[66] + 4*x[72] + 5*x[139] + 3*x[163] + 2*x[184] + 2*x[189] + 3*x[212] + 5*x[328] - x[391] - 5*x[392]
        - 3*x[393] - 4*x[394] - 5*x[395] - 5*x[396] - 4*x[397] - 2*x[398] - x[399] - 5*x[400] - 3*x[401]
        - 5*x[402] - x[403] - 2*x[404] - 5*x[405] + x[406] == 0)
    m.Equation(5*x[70] + 4*x[76] + 5*x[148] + 3*x[171] + 2*x[196] + 2*x[203] + 3*x[226] + 5*x[344] - x[406] - 5*x[407]
        - 3*x[408] - 4*x[409] - 5*x[410] - 5*x[411] - 4*x[412] - 2*x[413] - x[414] - 5*x[415] - 3*x[416]
        - 5*x[417] - x[418] - 2*x[419] - 5*x[420] + x[421] == 0)
    m.Equation(5*x[74] + 4*x[81] + 5*x[157] + 5*x[172] + 3*x[181] + 2*x[210] + 2*x[217] + 3*x[240] + 5*x[360] - x[421]
        - 5*x[422] - 5*x[423] - 3*x[424] - 4*x[425] - 5*x[426] - 5*x[427] - 4*x[428] - 2*x[429] - x[430]
        - 5*x[431] - 3*x[432] - 5*x[433] - x[434] - 2*x[435] - 5*x[436] + x[437] == 0)
    m.Equation(5*x[78] + 4*x[86] + x[134] + 5*x[166] + 5*x[183] + 3*x[192] + 2*x[224] + 2*x[231] + 3*x[256] + 5*x[375]
        - x[437] - 5*x[438] - 5*x[439] - 3*x[440] - 4*x[441] - 5*x[442] - 4*x[443] - 2*x[444] - x[445]
        - 5*x[446] - 3*x[447] - 5*x[448] - 5*x[449] - x[450] - 2*x[451] - 5*x[452] + x[453] == 0)
    m.Equation(5*x[83] + 4*x[91] + x[142] + 5*x[175] + 5*x[194] + 3*x[206] + 2*x[238] + 2*x[246] + 3*x[272] + 5*x[390]
        - x[453] - 5*x[454] - 3*x[455] - 4*x[456] - 5*x[457] - 4*x[458] - 2*x[459] - x[460] - 5*x[461]
        - 3*x[462] - 5*x[463] - 5*x[464] - x[465] - 2*x[466] - 5*x[467] + x[468] == 0)
    m.Equation(5*x[88] + 4*x[96] + x[151] + 5*x[186] + 5*x[208] + 3*x[220] + 2*x[254] + 2*x[262] + 3*x[288] + 5*x[405]
        - x[468] - 5*x[469] - 3*x[470] - 4*x[471] - 5*x[472] - 4*x[473] - 2*x[474] - x[475] - 5*x[476]
        - 3*x[477] - 5*x[478] - 5*x[479] - x[480] - 2*x[481] - 5*x[482] + x[483] == 0)
    m.Equation(5*x[93] + 4*x[101] + x[160] + 5*x[199] + 5*x[222] + 3*x[234] + 2*x[270] + 2*x[278] + 3*x[305]
        + 5*x[420] - x[483] - 5*x[484] - 3*x[485] - 4*x[486] - 5*x[487] - 4*x[488] - 2*x[489] - x[490]
        - 5*x[491] - 3*x[492] - 5*x[493] - 5*x[494] - 2*x[495] - 5*x[496] + x[497] == 0)
    m.Equation(5*x[98] + 4*x[106] + x[168] + 5*x[213] + 5*x[236] + 3*x[249] + 5*x[252] + 2*x[286] + 2*x[294]
        + 5*x[436] - x[497] - 5*x[498] - 3*x[499] - 4*x[500] - 5*x[501] - 4*x[502] - 2*x[503] - x[504]
        - 5*x[505] - 3*x[506] - 5*x[507] - 5*x[508] - 2*x[509] - 5*x[510] + x[511] == 0)
    m.Equation(5*x[103] + 4*x[111] + x[177] + 5*x[227] + 5*x[251] + 3*x[265] + 5*x[268] + 2*x[303] + 2*x[311]
        + 5*x[452] - x[511] - 5*x[512] - 3*x[513] - 4*x[514] - 5*x[515] - 4*x[516] - 2*x[517] - x[518]
        - 5*x[519] - 3*x[520] - 5*x[521] - 5*x[522] - 2*x[523] - 5*x[524] + x[525] == 0)
    m.Equation(5*x[108] + 4*x[116] + x[188] + 5*x[241] + 5*x[267] + 3*x[281] + 5*x[284] + 2*x[320] + 2*x[327]
        + 5*x[467] - x[525] - 5*x[526] - 3*x[527] - 4*x[528] - 5*x[529] - 4*x[530] - 2*x[531] - x[532]
        - 5*x[533] - 3*x[534] - 5*x[535] - 5*x[536] - 2*x[537] - 5*x[538] + x[539] == 0)
    m.Equation(5*x[113] + 4*x[121] + 4*x[182] + x[202] + 5*x[257] + 5*x[283] + 3*x[298] + 5*x[301] + 2*x[336]
        + 2*x[343] + 5*x[482] - x[539] - 5*x[540] - 3*x[541] - 4*x[542] - 5*x[543] - 4*x[544] - 2*x[545]
        - x[546] - 5*x[547] - 3*x[548] - 5*x[549] - 2*x[550] - 5*x[551] + x[552] == 0)
    m.Equation(5*x[118] + 4*x[127] + 4*x[193] + x[216] + 5*x[273] + 5*x[300] + 3*x[315] + 5*x[318] + 2*x[352]
        + 2*x[359] + 5*x[496] - x[552] - 5*x[553] - 3*x[554] - 4*x[555] - 5*x[556] - 4*x[557] - x[558]
        - 5*x[559] - 3*x[560] - 5*x[561] - 2*x[562] - 5*x[563] + x[564] == 0)
    m.Equation(5*x[123] + 4*x[133] + 4*x[207] + x[230] + 5*x[289] + 5*x[317] + 3*x[331] + 5*x[334] + 2*x[368]
        + 2*x[374] + 5*x[510] - x[564] - 5*x[565] - 3*x[566] - 4*x[567] - 5*x[568] - 4*x[569] - x[570]
        - 5*x[571] - 3*x[572] - 5*x[573] - 2*x[574] - 5*x[575] + x[576] == 0)
    m.Equation(5*x[129] + 4*x[141] + 4*x[221] + x[245] + 5*x[306] + 5*x[333] + 3*x[347] + 5*x[350] + 2*x[383]
        + 2*x[389] + 5*x[524] - x[576] - 5*x[577] - 3*x[578] - 4*x[579] - 5*x[580] - 4*x[581] - x[582]
        - 5*x[583] - 5*x[584] - 2*x[585] - 5*x[586] + x[587] == 0)
    m.Equation(5*x[136] + 4*x[150] + 4*x[235] + x[261] + 5*x[322] + 5*x[349] + 3*x[363] + 5*x[366] + 2*x[398]
        + 2*x[404] + 5*x[538] - x[587] - 5*x[588] - 3*x[589] - 4*x[590] - 5*x[591] - 4*x[592] - x[593]
        - 5*x[594] - 5*x[595] - 2*x[596] - 5*x[597] + x[598] == 0)
    m.Equation(5*x[144] + 4*x[159] + 4*x[250] + x[277] + 5*x[338] + 5*x[365] + 3*x[378] + 5*x[381] + 2*x[413]
        + 2*x[419] + 5*x[551] - x[598] - 5*x[599] - 3*x[600] - 4*x[601] - 5*x[602] - 4*x[603] - x[604]
        - 5*x[605] - 5*x[606] - 2*x[607] + x[608] == 0)
    m.Equation(5*x[153] + 4*x[195] + 4*x[266] + x[293] + 5*x[354] + 5*x[380] + 3*x[393] + 5*x[396] + 5*x[422]
        + 2*x[429] + 2*x[435] + 5*x[563] - x[608] - 5*x[609] - 3*x[610] - 4*x[611] - 5*x[612] - 4*x[613]
        - x[614] - 5*x[615] - 5*x[616] - 2*x[617] + x[618] == 0)
    m.Equation(5*x[162] + 4*x[209] + 4*x[282] + x[310] + 5*x[370] + 5*x[395] + 3*x[408] + 5*x[411] + 5*x[438]
        + 2*x[444] + 2*x[451] + 5*x[575] - x[618] - 5*x[619] - 3*x[620] - 4*x[621] - 5*x[622] - 4*x[623]
        - x[624] - 5*x[625] - 2*x[626] - 5*x[627] - 2*x[628] + x[629] == 0)
    m.Equation(5*x[170] + 4*x[223] + 4*x[299] + x[326] + 5*x[385] + 5*x[410] + 3*x[424] + 5*x[427] + 5*x[448]
        + 5*x[454] + 2*x[459] + 2*x[466] + 5*x[586] - x[629] - 5*x[630] - 3*x[631] - 4*x[632] - 5*x[633]
        - x[634] - 5*x[635] - 2*x[636] - 5*x[637] - 2*x[638] + x[639] == 0)
    m.Equation(5*x[180] + 4*x[237] + 4*x[316] + x[342] + 5*x[400] + 5*x[426] + 3*x[440] + 5*x[442] + 5*x[463]
        + 5*x[469] + 2*x[474] + 2*x[481] + 5*x[597] - x[639] - 5*x[640] - 3*x[641] - 4*x[642] - 5*x[643]
        - x[644] - 5*x[645] - 2*x[646] - 5*x[647] - 2*x[648] + x[649] == 0)
    m.Equation(5*x[191] + 4*x[253] + 4*x[332] + x[358] + 5*x[415] + 3*x[455] + 5*x[457] + 5*x[478] + 5*x[484]
        + 2*x[489] + 2*x[495] - x[649] - 5*x[650] - 3*x[651] - 4*x[652] - 5*x[653] - 5*x[654] - x[655]
        - x[656] - 5*x[657] - 2*x[658] - 5*x[659] - 2*x[660] + x[661] == 0)
    m.Equation(5*x[205] + 4*x[269] + 4*x[348] + x[373] + 5*x[431] + 3*x[470] + 5*x[472] + 5*x[493] + 5*x[498]
        + 2*x[503] + 2*x[509] - x[661] - 5*x[662] - 3*x[663] - 4*x[664] - 5*x[665] - 5*x[666] - x[667]
        - x[668] - 5*x[669] - 2*x[670] - 5*x[671] - 2*x[672] + x[673] == 0)
    m.Equation(5*x[219] + 3*x[242] + 4*x[285] + 4*x[364] + x[388] + 5*x[446] + 3*x[485] + 5*x[487] + 5*x[507]
        + 5*x[512] + 2*x[517] + 2*x[523] - x[673] - 5*x[674] - 3*x[675] - 4*x[676] - 5*x[677] - 5*x[678]
        - x[679] - x[680] - 5*x[681] - 2*x[682] - 5*x[683] - 2*x[684] + x[685] == 0)
    m.Equation(5*x[233] + 3*x[258] + 4*x[302] + 4*x[379] + x[403] + 5*x[461] + 3*x[499] + 5*x[501] + 5*x[521]
        + 5*x[526] + 2*x[531] + 2*x[537] - x[685] - 5*x[686] - 3*x[687] - 4*x[688] - 5*x[689] - 5*x[690]
        - x[691] - x[692] - 5*x[693] - 2*x[694] - 2*x[695] - 5*x[696] - 2*x[697] + x[698] == 0)
    m.Equation(x[197] + 5*x[248] + 3*x[274] + 4*x[319] + 4*x[394] + x[418] + 5*x[476] + 3*x[513] + 5*x[515] + 5*x[535]
        + 5*x[540] + 2*x[545] + 2*x[550] - x[698] - 5*x[699] - 3*x[700] - 4*x[701] - 5*x[702] - 5*x[703]
        - x[704] - 5*x[705] - 2*x[706] - 2*x[707] - 5*x[708] - 2*x[709] + x[710] == 0)
    m.Equation(x[211] + 5*x[264] + 3*x[290] + 4*x[335] + 4*x[409] + x[434] + 5*x[491] + 3*x[527] + 5*x[529] + 5*x[549]
        + 5*x[553] + 2*x[562] - x[710] - 5*x[711] - 3*x[712] - 3*x[713] - 4*x[714] - 5*x[715] - 5*x[716]
        - x[717] - 5*x[718] - 2*x[719] - 2*x[720] - 5*x[721] - 2*x[722] + x[723] == 0)
    m.Equation(x[225] + 5*x[280] + 3*x[307] + 4*x[351] + 4*x[425] + x[450] + 5*x[505] + 3*x[541] + 5*x[543] + 5*x[561]
        + 5*x[565] + 2*x[574] - x[723] - 5*x[724] - 3*x[725] - 3*x[726] - 4*x[727] - 5*x[728] - 5*x[729]
        - x[730] - 2*x[731] - 2*x[732] - 5*x[733] - 2*x[734] + x[735] == 0)
    m.Equation(3*x[126] + x[239] + 5*x[297] + 3*x[323] + 4*x[367] + 4*x[441] + x[465] + 5*x[519] + 3*x[554] + 5*x[556]
        + 5*x[573] + 5*x[577] + 2*x[585] - x[735] - 5*x[736] - 3*x[737] - 4*x[738] - 4*x[739] - 5*x[740]
        - 5*x[741] - x[742] - 2*x[743] - 2*x[744] - 5*x[745] - 2*x[746] + x[747] == 0)
    m.Equation(3*x[132] + x[255] + 5*x[314] + 3*x[339] + 4*x[382] + 4*x[456] + x[480] + 5*x[533] + 3*x[566] + 5*x[568]
        + 5*x[584] + 5*x[588] + 2*x[596] - x[747] - 2*x[748] - 5*x[749] - 3*x[750] - 4*x[751] - 4*x[752]
        - 5*x[753] - 5*x[754] - x[755] - 2*x[756] - 2*x[757] - 5*x[758] - 2*x[759] + x[760] == 0)
    m.Equation(3*x[140] + x[271] + 5*x[330] + 3*x[355] + 4*x[397] + 4*x[471] + 5*x[547] + 3*x[578] + 5*x[580]
        + 5*x[595] + 5*x[599] + 2*x[607] - x[760] - 2*x[761] - 5*x[762] - 3*x[763] - 4*x[764] - 4*x[765]
        - 5*x[766] - 5*x[767] - x[768] - 2*x[769] - 2*x[770] - 5*x[771] - 2*x[772] + x[773] == 0)
    m.Equation(3*x[149] + x[287] + 5*x[346] + 3*x[371] + 4*x[412] + 4*x[486] + 5*x[559] + 3*x[589] + 5*x[591]
        + 5*x[606] + 5*x[609] + 2*x[617] - x[773] - 2*x[774] - 3*x[775] - 5*x[776] - 3*x[777] - 4*x[778]
        - 4*x[779] - 5*x[780] - 5*x[781] - x[782] - 2*x[783] - 2*x[784] - 5*x[785] - 2*x[786] + x[787] == 0)
    m.Equation(3*x[158] + x[304] + 5*x[362] + 3*x[386] + 4*x[428] + 4*x[500] + 5*x[571] + 3*x[600] + 5*x[602]
        + 5*x[616] + 5*x[619] + 2*x[628] - x[787] - 2*x[788] - 3*x[789] - 5*x[790] - 3*x[791] - 4*x[792]
        - 4*x[793] - 5*x[794] - 5*x[795] - x[796] - 2*x[797] - 2*x[798] - 4*x[799] - 5*x[800] + x[801] == 0)
    m.Equation(3*x[167] + 5*x[201] + x[321] + 5*x[377] + 3*x[401] + 4*x[443] + 4*x[514] + 5*x[583] + 3*x[610]
        + 5*x[612] + 5*x[627] + 5*x[630] + 2*x[638] - x[801] - 2*x[802] - 3*x[803] - 5*x[804] - 3*x[805]
        - 4*x[806] - 4*x[807] - 5*x[808] - 5*x[809] - x[810] - 2*x[811] - 2*x[812] - 5*x[813] - 4*x[814]
        - 5*x[815] + x[816] == 0)
    m.Equation(3*x[176] + 5*x[215] + x[337] + 5*x[392] + 3*x[416] + 4*x[458] + 4*x[528] + 5*x[594] + 3*x[620]
        + 5*x[622] + 5*x[637] + 5*x[640] + 2*x[648] - x[816] - 2*x[817] - 3*x[818] - 5*x[819] - 3*x[820]
        - 4*x[821] - 4*x[822] - 5*x[823] - 5*x[824] - x[825] - 2*x[826] - 2*x[827] - 5*x[828] - 4*x[829]
        - 5*x[830] + x[831] == 0)
    m.Equation(3*x[187] + 5*x[229] + x[353] + 5*x[407] + 3*x[432] + 4*x[473] + 4*x[542] + 5*x[605] + 3*x[631]
        + 5*x[633] + 5*x[647] + 5*x[650] + 2*x[660] - x[831] - 2*x[832] - 3*x[833] - 5*x[834] - 3*x[835]
        - 4*x[836] - x[837] - 4*x[838] - 4*x[839] - 5*x[840] - 5*x[841] - 2*x[842] - 2*x[843] - 5*x[844]
        - 4*x[845] - 5*x[846] - x[847] + x[848] == 0)
    m.Equation(3*x[200] + 5*x[244] + x[369] + 5*x[423] + 3*x[447] + 4*x[488] + 4*x[555] + 5*x[615] + 3*x[641]
        + 5*x[643] + 5*x[659] + 5*x[662] + 2*x[672] + 3*x[775] - x[848] - 2*x[849] - 3*x[850] - 5*x[851]
        - 3*x[852] - 4*x[853] - x[854] - 4*x[855] - 4*x[856] - 5*x[857] - 2*x[858] - 2*x[859] - 5*x[860]
        - 4*x[861] - 5*x[862] - x[863] + x[864] == 0)
    m.Equation(3*x[214] + 5*x[260] + x[384] + 5*x[439] + 3*x[462] + 4*x[502] + 4*x[567] + 5*x[625] + 3*x[651]
        + 5*x[654] + 5*x[671] + 5*x[674] + 2*x[684] + 3*x[789] - x[864] - 2*x[865] - 3*x[866] - 5*x[867]
        - 3*x[868] - 4*x[869] - x[870] - 4*x[871] - 4*x[872] - 5*x[873] - 2*x[874] - 5*x[875] - 4*x[876]
        - 5*x[877] - x[878] + x[879] == 0)
    m.Equation(3*x[228] + 5*x[276] + x[399] + 3*x[477] + 4*x[516] + 4*x[579] + 5*x[635] + 3*x[663] + 5*x[666]
        + 5*x[683] + 5*x[686] + 2*x[697] + 3*x[713] + 4*x[739] + 3*x[803] - x[879] - 2*x[880] - 3*x[881]
        - 5*x[882] - 5*x[883] - 3*x[884] - 4*x[885] - x[886] - 4*x[887] - 4*x[888] - 5*x[889] - 2*x[890]
        - 5*x[891] - 4*x[892] - 5*x[893] - x[894] + x[895] == 0)
    m.Equation(3*x[243] + 5*x[292] + x[414] + 3*x[492] + 4*x[530] + 4*x[590] + 5*x[645] + 3*x[675] + 5*x[678]
        + 5*x[696] + 5*x[699] + 2*x[709] + 3*x[726] + 4*x[752] + 3*x[818] - x[895] - 2*x[896] - 3*x[897]
        - 5*x[898] - 5*x[899] - 3*x[900] - 4*x[901] - x[902] - 4*x[903] - 4*x[904] - 5*x[905] - 2*x[906]
        - 5*x[907] - 4*x[908] - 5*x[909] - x[910] + x[911] == 0)
    m.Equation(3*x[259] + 5*x[309] + x[430] + 3*x[506] + 4*x[544] + 4*x[601] + 5*x[657] + 3*x[687] + 5*x[690]
        + 5*x[708] + 5*x[711] + 2*x[722] + 3*x[737] + 4*x[765] + 3*x[833] - x[911] - 2*x[912] - 3*x[913]
        - 5*x[914] - 5*x[915] - 3*x[916] - 4*x[917] - x[918] - 4*x[919] - 4*x[920] - 5*x[921] - 2*x[922]
        - 5*x[923] - 4*x[924] - 5*x[925] - x[926] + x[927] == 0)
    m.Equation(3*x[275] + 5*x[325] + x[445] + 3*x[520] + 4*x[557] + 4*x[611] + 5*x[669] + 3*x[700] + 5*x[703]
        + 5*x[721] + 5*x[724] + 2*x[734] + 3*x[750] + 4*x[779] + 3*x[850] - x[927] - 2*x[928] - 3*x[929]
        - 5*x[930] - 5*x[931] - 3*x[932] - 4*x[933] - x[934] - 4*x[935] - 5*x[936] - 2*x[937] - 5*x[938]
        - 4*x[939] - 5*x[940] - x[941] + x[942] == 0)
    m.Equation(3*x[291] + 5*x[341] + x[460] + 3*x[534] + 4*x[569] + 4*x[621] + 5*x[681] + 3*x[712] + 5*x[716]
        + 5*x[733] + 5*x[736] + 2*x[746] + 3*x[763] + 4*x[793] + 4*x[799] + 3*x[866] - x[942] - 2*x[943]
        - 3*x[944] - 5*x[945] - 5*x[946] - 3*x[947] - 4*x[948] - x[949] - 4*x[950] - 5*x[951] - 2*x[952]
        - 5*x[953] - 4*x[954] - 5*x[955] - x[956] + x[957] == 0)
    m.Equation(3*x[308] + 5*x[357] + x[475] + 3*x[548] + 4*x[581] + 4*x[632] + 5*x[693] + 2*x[694] + 3*x[725]
        + 5*x[729] + 5*x[745] + 5*x[749] + 2*x[759] + 3*x[777] + 4*x[807] + 4*x[814] + 3*x[881] - x[957]
        - 2*x[958] - 3*x[959] - 5*x[960] - 5*x[961] - 3*x[962] - 4*x[963] - x[964] - 4*x[965] - 5*x[966]
        - 2*x[967] - 5*x[968] - 4*x[969] - 5*x[970] - x[971] + x[972] == 0)
    m.Equation(3*x[324] + 5*x[372] + x[490] + 3*x[560] + 4*x[592] + 4*x[642] + 5*x[705] + 2*x[706] + 5*x[741]
        + 5*x[758] + 5*x[762] + 2*x[772] + 3*x[791] + 4*x[822] + 4*x[829] + 3*x[897] - x[972] - 2*x[973]
        - 3*x[974] - 5*x[975] - 5*x[976] - 3*x[977] - 4*x[978] - x[979] - 4*x[980] - 5*x[981] - 2*x[982]
        - 5*x[983] - 4*x[984] - 5*x[985] - x[986] + x[987] == 0)
    m.Equation(3*x[340] + 5*x[387] + x[504] + 3*x[572] + 4*x[603] + 4*x[652] + 5*x[718] + 2*x[719] + 5*x[754]
        + 5*x[771] + 5*x[776] + 2*x[786] + 3*x[805] + 4*x[839] + 4*x[845] + 3*x[913] - x[987] - 2*x[988]
        - 3*x[989] - 5*x[990] - 5*x[991] - 3*x[992] - 4*x[993] - x[994] - 4*x[995] - 2*x[996] - 5*x[997]
        - 2*x[998] - 5*x[999] - 4*x[1000] - 5*x[1001] - x[1002] + x[1003] == 0)
    m.Equation(3*x[356] + 5*x[402] + x[518] + 4*x[613] + 4*x[664] + 2*x[731] + 5*x[767] + 5*x[785] + 5*x[790]
        + 3*x[820] + 4*x[856] + 4*x[861] + 3*x[929] - x[1003] - 2*x[1004] - 3*x[1005] - 5*x[1006]
        - 5*x[1007] - 3*x[1008] - 4*x[1009] - x[1010] - 4*x[1011] - 2*x[1012] - 5*x[1013] - 2*x[1014]
        - 5*x[1015] - 4*x[1016] - 5*x[1017] - x[1018] + x[1019] == 0)
    m.Equation(5*x[417] + x[532] + 4*x[623] + 4*x[676] + 2*x[743] + 5*x[781] + 5*x[800] + 5*x[804] + 3*x[835]
        + 4*x[872] + 4*x[876] + 3*x[944] - x[1019] - 2*x[1020] - 3*x[1021] - 5*x[1022] - 5*x[1023]
        - 3*x[1024] - 4*x[1025] - x[1026] - 4*x[1027] - 2*x[1028] - 5*x[1029] - 2*x[1030] - 5*x[1031]
        - 4*x[1032] - 5*x[1033] - x[1034] + x[1035] == 0)
    m.Equation(5*x[433] + x[546] + 4*x[688] + 2*x[756] + 5*x[795] + 5*x[815] + 5*x[819] + 3*x[852] + 4*x[888]
        + 4*x[892] + 3*x[959] - x[1035] - 2*x[1036] - 3*x[1037] - 5*x[1038] - 5*x[1039] - 3*x[1040]
        - 4*x[1041] - x[1042] - 4*x[1043] - 2*x[1044] - 5*x[1045] - 2*x[1046] - 5*x[1047] - 4*x[1048]
        - 5*x[1049] - x[1050] + x[1051] == 0)
    m.Equation(5*x[449] + x[558] + 2*x[626] + 4*x[701] + 2*x[769] + 5*x[809] + 5*x[830] + 5*x[834] + 3*x[868]
        + 4*x[904] + 4*x[908] + 3*x[974] - x[1051] - 2*x[1052] - 3*x[1053] - 5*x[1054] - 5*x[1055]
        - 3*x[1056] - 4*x[1057] - x[1058] - x[1059] - 4*x[1060] - 2*x[1061] - 2*x[1062] - 4*x[1063]
        - 5*x[1064] - x[1065] + x[1066] == 0)
    m.Equation(5*x[464] + x[570] + 2*x[636] + 4*x[714] + 2*x[783] + 5*x[824] + 5*x[846] + 5*x[851] + 3*x[884]
        + 4*x[920] + 4*x[924] + 3*x[989] - x[1066] - 2*x[1067] - 3*x[1068] - 5*x[1069] - 5*x[1070]
        - 3*x[1071] - 4*x[1072] - x[1073] - x[1074] - 4*x[1075] - 2*x[1076] - 2*x[1077] - 4*x[1078]
        - 5*x[1079] - x[1080] + x[1081] == 0)
    m.Equation(5*x[479] + x[582] + 2*x[646] + 4*x[727] + 2*x[797] + 5*x[841] + 5*x[862] + 5*x[867] + 3*x[900]
        + 4*x[935] + 4*x[939] + 3*x[1005] - x[1081] - 2*x[1082] - 5*x[1083] - 5*x[1084] - 3*x[1085]
        - 4*x[1086] - x[1087] - x[1088] - 4*x[1089] - 2*x[1090] - 2*x[1091] - 4*x[1092] - 5*x[1093]
        - x[1094] + x[1095] == 0)
    m.Equation(5*x[494] + x[593] + 2*x[658] + 4*x[738] + 2*x[811] + 5*x[857] + 5*x[877] + 5*x[882] + 3*x[916]
        + 4*x[950] + 4*x[954] + 3*x[1021] - x[1095] - 2*x[1096] - 3*x[1097] - 4*x[1098] - x[1099]
        - x[1100] - 4*x[1101] - 2*x[1102] - 2*x[1103] - 4*x[1104] - 5*x[1105] - x[1106] + x[1107] == 0)
    m.Equation(5*x[508] + x[604] + 2*x[670] + 4*x[751] + 5*x[813] + 2*x[826] + 5*x[873] + 5*x[893] + 5*x[898]
        + 3*x[932] + 4*x[965] + 4*x[969] + 3*x[1037] - x[1107] - 2*x[1108] - 3*x[1109] - 4*x[1110]
        - x[1111] - x[1112] - 4*x[1113] - 2*x[1114] - 2*x[1115] - 3*x[1116] - 4*x[1117] - 5*x[1118]
        - x[1119] + x[1120] == 0)
    m.Equation(5*x[522] + x[614] + 2*x[682] + 4*x[764] + 5*x[828] + 2*x[842] + 5*x[889] + 5*x[909] + 5*x[914]
        + 3*x[947] + 4*x[980] + 4*x[984] + 3*x[1053] - x[1120] - 2*x[1121] - x[1122] - 3*x[1123]
        - 4*x[1124] - x[1125] - x[1126] - 4*x[1127] - 2*x[1128] - 2*x[1129] - 3*x[1130] - 4*x[1131]
        - 5*x[1132] + x[1133] == 0)
    m.Equation(5*x[536] + x[624] + 2*x[695] + 4*x[778] + 5*x[844] + 2*x[858] + 5*x[905] + 5*x[925] + 5*x[930]
        + 3*x[962] + 4*x[995] + 4*x[1000] + 3*x[1068] - x[1133] - 2*x[1134] - x[1135] - 3*x[1136]
        - 4*x[1137] - x[1138] - x[1139] - 4*x[1140] - 2*x[1141] - 2*x[1142] - 3*x[1143] - 4*x[1144]
        - 5*x[1145] + x[1146] == 0)
    m.Equation(x[634] + 2*x[707] + 2*x[748] + 4*x[792] + 5*x[860] + 2*x[874] + 5*x[921] + 5*x[940] + 5*x[945]
        + 3*x[977] + 4*x[1011] + 4*x[1016] - x[1146] - 2*x[1147] - x[1148] - 3*x[1149] - 4*x[1150]
        - x[1151] - x[1152] - 4*x[1153] - 2*x[1154] - 3*x[1155] - 2*x[1156] - 3*x[1157] - 4*x[1158]
        - 5*x[1159] + x[1160] == 0)
    m.Equation(x[644] + 2*x[720] + 2*x[761] + 4*x[806] + 5*x[875] + 2*x[890] + 5*x[936] + 5*x[955] + 5*x[960]
        + 3*x[992] + 4*x[1027] + 4*x[1032] - x[1160] - 2*x[1161] - x[1162] - 3*x[1163] - 4*x[1164]
        - x[1165] - x[1166] - 4*x[1167] - 2*x[1168] - 3*x[1169] - 2*x[1170] - 3*x[1171] - 4*x[1172]
        - 5*x[1173] + x[1174] == 0)
    m.Equation(x[656] + 2*x[732] + 2*x[774] + 4*x[821] + 4*x[836] + x[837] + 5*x[891] + 2*x[906] + 5*x[951] + 5*x[970]
        + 5*x[975] + 3*x[1008] + 4*x[1043] + 4*x[1048] - x[1174] - x[1175] - 3*x[1176] - 4*x[1177]
        - x[1178] - x[1179] - 4*x[1180] - 3*x[1181] - 3*x[1182] - 2*x[1183] - 3*x[1184] - 4*x[1185]
        - 5*x[1186] + x[1187] == 0)
    m.Equation(5*x[653] + x[655] + x[668] + 2*x[744] + 2*x[788] + 4*x[838] + 4*x[853] + x[854] + 5*x[907] + 2*x[922]
        + 5*x[966] + 5*x[985] + 5*x[990] + 3*x[1024] + 4*x[1060] + 4*x[1063] - x[1187] - x[1188]
        - 3*x[1189] - 4*x[1190] - x[1191] - x[1192] - 4*x[1193] - 3*x[1194] - 3*x[1195] - 2*x[1196]
        - 3*x[1197] - 4*x[1198] + x[1199] == 0)
    m.Equation(5*x[665] + x[667] + x[680] + 2*x[757] + 2*x[802] + 4*x[855] + 4*x[869] + x[870] + 5*x[923] + 2*x[937]
        + 5*x[981] + 5*x[1001] + 5*x[1006] + 3*x[1040] + 4*x[1075] + 4*x[1078] - x[1199] - x[1200]
        - 3*x[1201] - 4*x[1202] - x[1203] - x[1204] - 4*x[1205] - 3*x[1206] - 3*x[1207] - 2*x[1208]
        - 3*x[1209] - 4*x[1210] + x[1211] == 0)
    m.Equation(5*x[677] + x[679] + x[692] + 2*x[770] + 2*x[817] + 4*x[871] + 4*x[885] + x[886] + 5*x[938] + 2*x[952]
        + 5*x[997] + 5*x[1017] + 5*x[1022] + 3*x[1056] + 4*x[1089] + 4*x[1092] - x[1211] - x[1212]
        - 3*x[1213] - 4*x[1214] - x[1215] - x[1216] - 4*x[1217] - 3*x[1218] - 3*x[1219] - 2*x[1220]
        - 3*x[1221] - 4*x[1222] + x[1223] == 0)
    m.Equation(5*x[689] + x[691] + 2*x[784] + 2*x[832] + 4*x[887] + 4*x[901] + x[902] + 5*x[953] + 2*x[967]
        + 5*x[1013] + 5*x[1033] + 5*x[1038] + 3*x[1071] + 4*x[1101] + 4*x[1104] - x[1223] - x[1224]
        - 3*x[1225] - 4*x[1226] - x[1227] - x[1228] - 4*x[1229] - 3*x[1230] - 3*x[1231] - 2*x[1232]
        - 3*x[1233] - 4*x[1234] + x[1235] == 0)
    m.Equation(5*x[702] + x[704] + 2*x[798] + x[847] + 2*x[849] + 4*x[903] + 4*x[917] + x[918] + 5*x[968] + 2*x[982]
        + 5*x[1029] + 5*x[1049] + 5*x[1054] + 3*x[1085] + 4*x[1113] + 4*x[1117] - x[1235] - x[1236]
        - 3*x[1237] - 4*x[1238] - x[1239] - x[1240] - 4*x[1241] - 3*x[1242] - 3*x[1243] - 2*x[1244]
        - 3*x[1245] - 4*x[1246] + x[1247] == 0)
    m.Equation(5*x[715] + x[717] + 2*x[812] + x[863] + 2*x[865] + 4*x[919] + 4*x[933] + x[934] + 5*x[983] + 2*x[998]
        + 5*x[1045] + 5*x[1064] + 5*x[1069] + 3*x[1097] + 4*x[1127] + 4*x[1131] - x[1247] - x[1248]
        - 3*x[1249] - x[1250] - x[1251] - 4*x[1252] - 3*x[1253] - 3*x[1254] - 2*x[1255] - 3*x[1256]
        - 4*x[1257] + x[1258] == 0)
    m.Equation(5*x[728] + x[730] + 2*x[827] + x[878] + 2*x[880] + 4*x[948] + x[949] + 5*x[999] + 2*x[1014] + 5*x[1079]
        + 5*x[1083] + 3*x[1109] + 4*x[1140] + 4*x[1144] - x[1258] - x[1259] - x[1260] - x[1261]
        - 4*x[1262] - 3*x[1263] - 3*x[1264] - 2*x[1265] - 3*x[1266] - 4*x[1267] + x[1268] == 0)
    m.Equation(5*x[740] + x[742] + 2*x[843] + x[894] + 2*x[896] + 4*x[963] + x[964] + 5*x[1015] + 2*x[1030]
        + 5*x[1093] + 3*x[1123] + 4*x[1153] + 4*x[1158] - x[1268] - x[1269] - 4*x[1270] - x[1271]
        - x[1272] - 4*x[1273] - 3*x[1274] - 3*x[1275] - 2*x[1276] - 3*x[1277] - 4*x[1278] + x[1279] == 0)
    m.Equation(5*x[753] + x[755] + 2*x[859] + x[910] + 2*x[912] + 4*x[978] + x[979] + 5*x[1031] + 2*x[1046]
        + 5*x[1105] + 3*x[1136] + 4*x[1167] + 4*x[1172] - x[1279] - x[1280] - 4*x[1281] - x[1282]
        - x[1283] - 3*x[1284] - 3*x[1285] - 2*x[1286] - 3*x[1287] - 4*x[1288] + x[1289] == 0)
    m.Equation(5*x[766] + x[768] + x[926] + 2*x[928] + 4*x[993] + x[994] + 5*x[1047] + 2*x[1062] + 5*x[1118]
        + 3*x[1149] + 4*x[1180] + 4*x[1185] - x[1289] - x[1290] - 4*x[1291] - x[1292] - x[1293]
        - 4*x[1294] - 3*x[1295] - 3*x[1296] - 2*x[1297] - 3*x[1298] - 4*x[1299] + x[1300] == 0)
    m.Equation(5*x[780] + x[782] + x[941] + 2*x[943] + 4*x[1009] + x[1010] + 2*x[1077] + 5*x[1132] + 3*x[1163]
        + 4*x[1193] + 4*x[1198] - x[1300] - x[1301] - 4*x[1302] - x[1303] - 4*x[1304] - 3*x[1305]
        - 3*x[1306] - 2*x[1307] - 3*x[1308] - 4*x[1309] + x[1310] == 0)
    m.Equation(5*x[794] + x[796] + x[956] + 2*x[958] + 4*x[1025] + x[1026] + 2*x[1091] + x[1122] + 5*x[1145]
        + 3*x[1176] + 4*x[1205] + 4*x[1210] - x[1310] - x[1311] - 4*x[1312] - x[1313] - 4*x[1314]
        - 3*x[1315] - 3*x[1316] - 2*x[1317] - 3*x[1318] + x[1319] == 0)
    m.Equation(5*x[808] + x[810] + x[971] + 2*x[973] + 4*x[1041] + x[1042] + 2*x[1103] + x[1135] + 5*x[1159]
        + 3*x[1189] + 4*x[1217] + 4*x[1222] - x[1319] - x[1320] - 4*x[1321] - x[1322] - 4*x[1323]
        - 3*x[1324] - 3*x[1325] - 2*x[1326] - 3*x[1327] + x[1328] == 0)
    m.Equation(5*x[823] + x[825] + x[986] + 2*x[988] + 4*x[1057] + x[1058] + 2*x[1115] + x[1148] + 5*x[1173]
        + 3*x[1201] + 4*x[1229] + 4*x[1234] - x[1328] - x[1329] - 4*x[1330] - x[1331] - 4*x[1332]
        - 3*x[1333] - 2*x[1334] - 3*x[1335] + x[1336] == 0)
    m.Equation(5*x[840] + x[1002] + 2*x[1004] + 4*x[1072] + x[1073] + 2*x[1129] + x[1162] + 3*x[1182] + 5*x[1186]
        + 3*x[1213] + 4*x[1241] + 4*x[1246] - x[1336] - x[1337] - 4*x[1338] - x[1339] - 4*x[1340]
        - 3*x[1341] - 2*x[1342] - 3*x[1343] + x[1344] == 0)
    m.Equation(x[1018] + 2*x[1020] + 4*x[1086] + x[1087] + 2*x[1142] + x[1175] + 3*x[1195] + 3*x[1225] + 4*x[1252]
        + 4*x[1257] - x[1344] - x[1345] - 4*x[1346] - x[1347] - 4*x[1348] - 3*x[1349] - 2*x[1350]
        - 3*x[1351] + x[1352] == 0)
    m.Equation(x[1034] + 2*x[1036] + 4*x[1098] + x[1099] + 2*x[1156] + x[1188] + 3*x[1207] + 3*x[1237] + 4*x[1262]
        + 4*x[1267] - x[1352] - x[1353] - 4*x[1354] - x[1355] - 4*x[1356] - 3*x[1357] - 2*x[1358]
        - 3*x[1359] + x[1360] == 0)
    m.Equation(5*x[883] + 2*x[996] + x[1050] + 2*x[1052] + 4*x[1110] + x[1111] + 2*x[1170] + x[1200] + 3*x[1219]
        + 3*x[1249] + 4*x[1273] + 4*x[1278] - x[1360] - x[1361] - 4*x[1362] - x[1363] - 4*x[1364]
        - 3*x[1365] - 2*x[1366] - 3*x[1367] + x[1368] == 0)
    m.Equation(5*x[899] + 2*x[1012] + x[1065] + 2*x[1067] + 4*x[1124] + x[1125] + 2*x[1183] + x[1212] + 3*x[1231]
        + 4*x[1288] - x[1368] - x[1369] - 4*x[1370] - x[1371] - 4*x[1372] - 3*x[1373] - 2*x[1374]
        - 3*x[1375] - 4*x[1376] + x[1377] == 0)
    m.Equation(5*x[915] + 2*x[1028] + x[1080] + 2*x[1082] + 4*x[1137] + x[1138] + 2*x[1196] + x[1224] + 3*x[1243]
        + 4*x[1270] + 4*x[1299] - x[1377] - x[1378] - 4*x[1379] - x[1380] - 4*x[1381] - 3*x[1382]
        - 2*x[1383] - 3*x[1384] - 4*x[1385] + x[1386] == 0)
    m.Equation(5*x[931] + 2*x[1044] + x[1094] + 2*x[1096] + 4*x[1150] + x[1151] + 2*x[1208] + x[1236] + 3*x[1254]
        + 4*x[1281] + 4*x[1309] - x[1386] - x[1387] - 4*x[1388] - x[1389] - 4*x[1390] - 3*x[1391]
        - 2*x[1392] - 3*x[1393] - 4*x[1394] + x[1395] == 0)
    m.Equation(5*x[946] + 2*x[1061] + x[1106] + 2*x[1108] + 4*x[1164] + x[1165] + 2*x[1220] + x[1248] + 3*x[1264]
        + 4*x[1291] - x[1395] - x[1396] - 4*x[1397] - x[1398] - 4*x[1399] - 3*x[1400] - 3*x[1401]
        - 4*x[1402] + x[1403] == 0)
    m.Equation(5*x[961] + 2*x[1076] + x[1119] + 2*x[1121] + 3*x[1155] + 4*x[1177] + x[1178] + 2*x[1232] + x[1259]
        + 3*x[1275] + 4*x[1302] - x[1403] - x[1404] - 4*x[1405] - x[1406] - 4*x[1407] - 3*x[1408]
        - 3*x[1409] - 4*x[1410] + x[1411] == 0)
    m.Equation(5*x[976] + 2*x[1090] + 2*x[1134] + 3*x[1169] + 4*x[1190] + x[1191] + 2*x[1244] + x[1269] + 3*x[1285]
        + 4*x[1312] - x[1411] - x[1412] - 4*x[1413] - 4*x[1414] - 3*x[1415] - 4*x[1416] + x[1417] == 0)
    m.Equation(5*x[991] + 2*x[1102] + 3*x[1116] + 2*x[1147] + 3*x[1181] + 4*x[1202] + x[1203] + 2*x[1255] + x[1280]
        + 3*x[1296] + 4*x[1321] - x[1417] - x[1418] - 4*x[1419] - 4*x[1420] - x[1421] - 3*x[1422]
        - 4*x[1423] + x[1424] == 0)
    m.Equation(5*x[1007] + 2*x[1114] + 3*x[1130] + 2*x[1161] + 3*x[1194] + 4*x[1214] + x[1215] + 2*x[1265] + x[1290]
        + 3*x[1306] + 4*x[1330] - x[1424] - x[1425] - 4*x[1426] - 4*x[1427] - x[1428] - 3*x[1429]
        - 4*x[1430] + x[1431] == 0)
    m.Equation(5*x[1023] + 2*x[1128] + 3*x[1143] + 3*x[1206] + 4*x[1226] + x[1227] + 2*x[1276] + x[1301] + 3*x[1316]
        + 4*x[1338] - x[1431] - x[1432] - 4*x[1433] - x[1434] - 3*x[1435] - 4*x[1436] + x[1437] == 0)
    m.Equation(5*x[1039] + 2*x[1141] + 3*x[1157] + 3*x[1218] + 4*x[1238] + x[1239] + 2*x[1286] + x[1311] + 3*x[1325]
        + 4*x[1346] - x[1437] - x[1438] - 4*x[1439] - x[1440] - 3*x[1441] - 4*x[1442] + x[1443] == 0)
    m.Equation(5*x[1055] + x[1059] + 2*x[1154] + 3*x[1171] + 3*x[1230] + x[1250] + 2*x[1297] + x[1320] + 3*x[1333]
        + 4*x[1354] - x[1443] - x[1444] - 4*x[1445] - x[1446] - 3*x[1447] - 4*x[1448] + x[1449] == 0)
    m.Equation(5*x[1070] + x[1074] + 2*x[1168] + 3*x[1184] + 3*x[1242] + x[1260] + 2*x[1307] + x[1329] + 3*x[1341]
        + 4*x[1362] - x[1449] - x[1450] - 4*x[1451] - x[1452] - 3*x[1453] - 4*x[1454] + x[1455] == 0)
    m.Equation(5*x[1084] + x[1088] + 3*x[1197] + 3*x[1253] + x[1271] + 2*x[1317] + x[1337] + 3*x[1349] + 4*x[1370]
        - x[1455] - x[1456] - 4*x[1457] - x[1458] - 3*x[1459] - 4*x[1460] + x[1461] == 0)
    m.Equation(x[1100] + 3*x[1209] + 3*x[1263] + x[1282] + 2*x[1326] + x[1345] + 3*x[1357] + 4*x[1379] - x[1461]
        - x[1462] - x[1463] - 3*x[1464] - 4*x[1465] + x[1466] == 0)
    m.Equation(x[1112] + 3*x[1221] + 3*x[1274] + x[1292] + 2*x[1334] + x[1353] + 3*x[1365] + 4*x[1388] - x[1466]
        - x[1467] - x[1468] - 3*x[1469] - 4*x[1470] + x[1471] == 0)
    m.Equation(x[1126] + 3*x[1233] + 3*x[1284] + x[1303] + 2*x[1342] + x[1361] + 3*x[1373] + 4*x[1397] - x[1471]
        - x[1472] - 2*x[1473] - x[1474] - 3*x[1475] - 4*x[1476] + x[1477] == 0)
    m.Equation(x[1139] + 3*x[1245] + 3*x[1295] + x[1313] + 2*x[1350] + x[1369] + 3*x[1382] + 4*x[1405] - x[1477]
        - x[1478] - 2*x[1479] - x[1480] - 3*x[1481] - 4*x[1482] + x[1483] == 0)
    m.Equation(x[1152] + 3*x[1256] + 3*x[1305] + x[1322] + 2*x[1358] + x[1378] + 3*x[1391] + 4*x[1413] - x[1483]
        - x[1484] - 2*x[1485] - x[1486] - 4*x[1487] + x[1488] == 0)
    m.Equation(x[1166] + 3*x[1266] + 3*x[1315] + x[1331] + 2*x[1366] + x[1387] + 3*x[1400] + 4*x[1419] - x[1488]
        - x[1489] - 2*x[1490] - 4*x[1491] - x[1492] - 4*x[1493] + x[1494] == 0)
    m.Equation(x[1179] + 3*x[1277] + 3*x[1324] + x[1339] + 2*x[1374] + x[1396] + 3*x[1408] + 4*x[1426] - x[1494]
        - x[1495] - 2*x[1496] - 4*x[1497] - x[1498] + x[1499] == 0)
    m.Equation(x[1192] + 3*x[1287] + x[1347] + 2*x[1383] + x[1404] - x[1499] - 2*x[1500] - 4*x[1501] - x[1502]
        + x[1503] == 0)
    m.Equation(x[1204] + 3*x[1298] + x[1355] + 2*x[1392] + x[1412] - x[1503] - 2*x[1504] - 4*x[1505] - x[1506]
        - x[1507] + x[1508] == 0)
    m.Equation(x[1216] + 3*x[1308] + x[1363] + x[1418] - x[1508] - 2*x[1509] - 4*x[1510] - x[1511] - x[1512] + x[1513] == 0)
    m.Equation(x[1228] + 3*x[1318] + x[1371] + x[1421] + x[1425] - x[1513] - 2*x[1514] - 4*x[1515] - x[1516] - x[1517]
        + x[1518] == 0)
    m.Equation(x[1240] + 3*x[1327] + x[1380] + x[1428] + x[1432] - x[1518] - 2*x[1519] - 4*x[1520] - x[1521] + x[1522] == 0)
    m.Equation(x[1251] + 3*x[1335] + x[1389] + x[1434] + x[1438] - x[1522] - 2*x[1523] - 4*x[1524] - x[1525] + x[1526] == 0)
    m.Equation(x[1261] + 3*x[1343] + x[1398] + x[1440] + x[1444] - x[1526] - 2*x[1527] - 4*x[1528] - x[1529] + x[1530] == 0)
    m.Equation(x[1272] + 3*x[1351] + x[1406] + x[1446] + x[1450] - x[1530] - 2*x[1531] - 2*x[1532] - 4*x[1533]
        - x[1534] + x[1535] == 0)
    m.Equation(x[1283] + 3*x[1359] + x[1452] + x[1456] - x[1535] - 2*x[1536] - 2*x[1537] - x[1538] + x[1539] == 0)
    m.Equation(x[1293] + 3*x[1367] + x[1458] + x[1462] - x[1539] - 2*x[1540] - x[1541] + x[1542] == 0)
    m.Equation(3*x[1375] + x[1463] + x[1467] + 2*x[1473] + 4*x[1491] - x[1542] - 2*x[1543] - x[1544] + x[1545] == 0)
    m.Equation(3*x[1384] + x[1468] + x[1472] + 2*x[1479] + 4*x[1497] - x[1545] - 2*x[1546] - x[1547] - 2*x[1548]
        + x[1549] == 0)
    m.Equation(3*x[1393] + x[1474] + x[1478] + 2*x[1485] + 4*x[1501] - x[1549] - 2*x[1550] - x[1551] - 2*x[1552]
        + x[1553] == 0)
    m.Equation(3*x[1401] + x[1480] + x[1484] + 2*x[1490] + 4*x[1505] - x[1553] - 2*x[1554] - x[1555] - 2*x[1556]
        + x[1557] == 0)
    m.Equation(4*x[1294] + 3*x[1409] + x[1486] + x[1489] + 2*x[1496] + 4*x[1510] - x[1557] - 2*x[1558] - x[1559]
        - 2*x[1560] + x[1561] == 0)
    m.Equation(4*x[1304] + 3*x[1415] + x[1492] + x[1495] + 2*x[1500] + x[1506] + 4*x[1515] - x[1561] - 2*x[1562]
        - x[1563] - 2*x[1564] + x[1565] == 0)
    m.Equation(4*x[1314] + 3*x[1422] + x[1498] + 2*x[1504] + x[1511] + 4*x[1520] - x[1565] - 2*x[1566] - x[1567]
        - x[1568] - 2*x[1569] + x[1570] == 0)
    m.Equation(4*x[1323] + 3*x[1429] + x[1502] + 2*x[1509] + x[1516] + 4*x[1524] + 2*x[1531] - x[1570] - 2*x[1571]
        - x[1572] - x[1573] - 2*x[1574] + x[1575] == 0)
    m.Equation(4*x[1332] + 3*x[1435] + x[1507] + 2*x[1514] + x[1521] + 4*x[1528] + 2*x[1536] - x[1575] - 2*x[1576]
        - x[1577] - x[1578] - 2*x[1579] + x[1580] == 0)
    m.Equation(4*x[1340] + 3*x[1441] + x[1512] + 2*x[1519] + x[1525] + 4*x[1533] + 2*x[1540] - x[1580] - 2*x[1581]
        - 2*x[1582] - x[1583] - x[1584] - 2*x[1585] + x[1586] == 0)
    m.Equation(4*x[1348] + 3*x[1447] + x[1517] + 2*x[1523] + x[1529] + 2*x[1543] - x[1586] - 2*x[1587] - 2*x[1588]
        - x[1589] - x[1590] - 2*x[1591] + x[1592] == 0)
    m.Equation(4*x[1356] + 3*x[1453] + 2*x[1527] + x[1534] + 2*x[1546] - x[1592] - 2*x[1593] - 2*x[1594] - x[1595]
        - x[1596] - 2*x[1597] + x[1598] == 0)
    m.Equation(4*x[1364] + 3*x[1459] + 2*x[1532] + x[1538] + 2*x[1550] - x[1598] - 2*x[1599] - 2*x[1600] - x[1601]
        - x[1602] - 2*x[1603] + x[1604] == 0)
    m.Equation(4*x[1372] + 3*x[1464] + 2*x[1537] + x[1541] + 2*x[1554] - x[1604] - 2*x[1605] - 2*x[1606] - x[1607]
        - x[1608] - 2*x[1609] + x[1610] == 0)
    m.Equation(4*x[1381] + 3*x[1469] + x[1544] + 2*x[1558] - x[1610] - 2*x[1611] - 2*x[1612] - x[1613] - 2*x[1614]
        + x[1615] == 0)
    m.Equation(4*x[1390] + 3*x[1475] + x[1547] + 2*x[1562] - x[1615] - 2*x[1616] - 2*x[1617] - x[1618] - 2*x[1619]
        + x[1620] == 0)
    m.Equation(4*x[1399] + 3*x[1481] + x[1551] + 2*x[1566] + x[1567] - x[1620] - 2*x[1621] - 2*x[1622] - x[1623]
        - 2*x[1624] + x[1625] == 0)
    m.Equation(4*x[1407] + x[1555] + 2*x[1571] + x[1572] - x[1625] - 2*x[1626] - 2*x[1627] - x[1628] - 2*x[1629]
        + x[1630] == 0)
    m.Equation(4*x[1414] + x[1559] + 2*x[1576] + x[1577] - x[1630] - 2*x[1631] - 2*x[1632] - 2*x[1633] + x[1634] == 0)
    m.Equation(4*x[1420] + x[1563] + 2*x[1581] + x[1583] - x[1634] - 2*x[1635] - 2*x[1636] - 2*x[1637] + x[1638] == 0)
    m.Equation(4*x[1376] + 4*x[1427] + x[1568] + 2*x[1587] + x[1589] - x[1638] - 2*x[1639] - 2*x[1640] - 2*x[1641]
        + x[1642] == 0)
    m.Equation(4*x[1385] + 4*x[1433] + x[1573] + 2*x[1582] + 2*x[1593] + x[1595] - x[1642] - 2*x[1643] - 2*x[1644]
        - 2*x[1645] + x[1646] == 0)
    m.Equation(4*x[1394] + 4*x[1439] + x[1578] + 2*x[1588] + 2*x[1599] + x[1601] - x[1646] - 2*x[1647] - 2*x[1648]
        - 2*x[1649] + x[1650] == 0)
    m.Equation(4*x[1402] + 4*x[1445] + x[1584] + 2*x[1594] + 2*x[1605] + x[1607] - x[1650] - 2*x[1651] - 2*x[1652]
        + x[1653] == 0)
    m.Equation(4*x[1410] + 4*x[1451] + x[1590] + 2*x[1600] + 2*x[1611] + x[1613] - x[1653] - 2*x[1654] - 2*x[1655]
        + x[1656] == 0)
    m.Equation(4*x[1416] + 4*x[1457] + x[1596] + 2*x[1606] + 2*x[1616] + x[1618] - x[1656] - 2*x[1657] - 2*x[1658]
        + x[1659] == 0)
    m.Equation(4*x[1423] + x[1602] + 2*x[1612] + 2*x[1621] + x[1623] - x[1659] - 2*x[1660] - 2*x[1661] + x[1662] == 0)
    m.Equation(4*x[1430] + 2*x[1548] + x[1608] + 2*x[1617] + 2*x[1626] + x[1628] - x[1662] - 2*x[1663] - 2*x[1664]
        + x[1665] == 0)
    m.Equation(4*x[1436] + 2*x[1552] + 2*x[1622] + 2*x[1631] - x[1665] - 2*x[1666] - 2*x[1667] + x[1668] == 0)
    m.Equation(4*x[1442] + 2*x[1556] + 2*x[1627] + 2*x[1635] - x[1668] - 2*x[1669] - 2*x[1670] + x[1671] == 0)
    m.Equation(4*x[1448] + 2*x[1560] + 2*x[1632] + 2*x[1639] - x[1671] - 2*x[1672] + x[1673] == 0)
    m.Equation(4*x[1454] + 2*x[1564] + 2*x[1636] + 2*x[1643] - x[1673] - 2*x[1674] + x[1675] == 0)
    m.Equation(4*x[1460] + 2*x[1569] + 2*x[1640] + 2*x[1647] - x[1675] - 2*x[1676] + x[1677] == 0)
    m.Equation(4*x[1465] + 2*x[1574] + 2*x[1644] + 2*x[1651] - x[1677] - 2*x[1678] + x[1679] == 0)
    m.Equation(4*x[1470] + 2*x[1579] + 2*x[1648] + 2*x[1654] - x[1679] - 2*x[1680] + x[1681] == 0)
    m.Equation(4*x[1476] + 2*x[1585] + 2*x[1657] - x[1681] - 2*x[1682] + x[1683] == 0)
    m.Equation(4*x[1482] + 2*x[1591] + 2*x[1660] - x[1683] - 2*x[1684] + x[1685] == 0)
    m.Equation(4*x[1487] + 2*x[1597] + 2*x[1663] - x[1685] - 2*x[1686] + x[1687] == 0)
    m.Equation(4*x[1493] + 2*x[1603] + 2*x[1666] - x[1687] + x[1688] == 0)
    m.Equation(2*x[1609] + 2*x[1669] - x[1688] + x[1689] == 0)
    m.Equation(2*x[1614] + 2*x[1672] - x[1689] + x[1690] == 0)
    m.Equation(2*x[1619] + 2*x[1674] - x[1690] + x[1691] == 0)
    m.Equation(2*x[1624] + 2*x[1676] - x[1691] + x[1692] == 0)
    m.Equation(2*x[1629] + 2*x[1678] - x[1692] + x[1693] == 0)
    m.Equation(2*x[1633] + 2*x[1680] - x[1693] + x[1694] == 0)
    m.Equation(2*x[1637] + 2*x[1682] - x[1694] + x[1695] == 0)
    m.Equation(2*x[1641] + 2*x[1684] - x[1695] + x[1696] == 0)
    m.Equation(2*x[1645] + 2*x[1686] - x[1696] + x[1697] == 0)
    m.Equation(2*x[1649] - x[1697] + x[1698] == 0)
    m.Equation(2*x[1652] - x[1698] + x[1699] == 0)
    m.Equation(2*x[1655] - x[1699] + x[1700] == 0)
    m.Equation(2*x[1658] - x[1700] + x[1701] == 0)
    m.Equation(2*x[1661] - x[1701] + x[1702] == 0)
    m.Equation(2*x[1664] - x[1702] + x[1703] == 0)
    m.Equation(2*x[1667] - x[1703] + x[1704] == 0)
    m.Equation(2*x[1670] - x[1704] + x[1705] == 0)
    m.Equation(x[1706] - x[1705] == 0)
    m.Equation(x[1707] - x[1706] == 0)
    m.Equation(x[1708] - 30*x[295] - 31*x[312] - 32*x[328] - 33*x[344] - 34*x[360] - 35*x[375] - 36*x[390] - 37*x[405]
        - 38*x[420] - 39*x[436] - 40*x[452] - 41*x[467] - 42*x[482] - 43*x[496] - 44*x[510] - 45*x[524]
        - 46*x[538] - 47*x[551] - 48*x[563] - 49*x[575] - 50*x[586] - 51*x[597] == 0)
    m.Equation(x[1709] - 71*x[847] - 72*x[863] - 73*x[878] - 74*x[894] - 75*x[910] - 76*x[926] - 77*x[941] - 78*x[956]
        - 79*x[971] - 80*x[986] - 81*x[1002] - 82*x[1018] - 83*x[1034] - 84*x[1050] - 85*x[1065]
        - 86*x[1080] - 87*x[1094] - 88*x[1106] - 89*x[1119] == 0)
    m.Equation(x[1710] - 22*x[178] - 23*x[189] - 24*x[203] - 25*x[217] - 26*x[231] - 27*x[246] - 28*x[262] - 29*x[278]
        - 30*x[294] - 31*x[311] - 32*x[327] - 33*x[343] - 34*x[359] - 35*x[374] - 36*x[389] - 37*x[404]
        - 38*x[419] - 39*x[435] - 40*x[451] - 41*x[466] - 42*x[481] - 43*x[495] - 44*x[509] - 45*x[523]
        - 46*x[537] - 47*x[550] - 48*x[562] - 49*x[574] - 50*x[585] - 51*x[596] - 52*x[607] - 53*x[617]
        - 54*x[628] - 55*x[638] - 56*x[648] - 57*x[660] - 58*x[672] - 59*x[684] - 60*x[697] - 61*x[709]
        - 62*x[722] - 63*x[734] - 64*x[746] - 65*x[759] - 66*x[772] - 67*x[786] == 0)
    m.Equation(x[1711] - 17*x[134] - 18*x[142] - 19*x[151] - 20*x[160] - 21*x[168] - 22*x[177] - 23*x[188] - 24*x[202]
        - 25*x[216] - 26*x[230] - 27*x[245] - 28*x[261] - 29*x[277] - 30*x[293] - 31*x[310] - 32*x[326]
        - 33*x[342] - 34*x[358] - 35*x[373] - 36*x[388] - 37*x[403] - 38*x[418] - 39*x[434] - 40*x[450]
        - 41*x[465] - 42*x[480] == 0)
    m.Equation(x[1712] - 113*x[1376] - 114*x[1385] - 115*x[1394] - 116*x[1402] - 117*x[1410] - 118*x[1416]
        - 119*x[1423] - 120*x[1430] - 121*x[1436] - 122*x[1442] - 123*x[1448] - 124*x[1454] - 125*x[1460]
        - 126*x[1465] - 127*x[1470] - 128*x[1476] - 129*x[1482] - 130*x[1487] - 131*x[1493] == 0)
    m.Equation(x[1713] - 24*x[201] - 25*x[215] - 26*x[229] - 27*x[244] - 28*x[260] - 29*x[276] - 30*x[292] - 31*x[309]
        - 32*x[325] - 33*x[341] - 34*x[357] - 35*x[372] - 36*x[387] - 37*x[402] - 38*x[417] - 39*x[433]
        - 40*x[449] - 41*x[464] - 42*x[479] - 43*x[494] - 44*x[508] - 45*x[522] - 46*x[536] == 0)
    m.Equation(x[1714] - x[56] - 2*x[60] - 3*x[64] - 4*x[68] - 5*x[72] - 6*x[76] - 7*x[81] - 8*x[86] - 9*x[91]
        - 10*x[96] - 11*x[101] - 12*x[106] - 13*x[111] - 14*x[116] - 15*x[121] - 16*x[127] - 17*x[133]
        - 18*x[141] - 19*x[150] - 20*x[159] == 0)
    m.Equation(x[1715] - 40*x[448] - 41*x[463] - 42*x[478] - 43*x[493] - 44*x[507] - 45*x[521] - 46*x[535] - 47*x[549]
        - 48*x[561] - 49*x[573] - 50*x[584] - 51*x[595] - 52*x[606] - 53*x[616] - 54*x[627] - 55*x[637]
        - 56*x[647] - 57*x[659] - 58*x[671] - 59*x[683] - 60*x[696] - 61*x[708] - 62*x[721] - 63*x[733]
        - 64*x[745] - 65*x[758] - 66*x[771] - 67*x[785] - 68*x[800] - 69*x[815] - 70*x[830] - 71*x[846]
        - 72*x[862] - 73*x[877] - 74*x[893] - 75*x[909] - 76*x[925] - 77*x[940] - 78*x[955] - 79*x[970]
        - 80*x[985] - 81*x[1001] - 82*x[1017] - 83*x[1033] - 84*x[1049] - 85*x[1064] - 86*x[1079]
        - 87*x[1093] - 88*x[1105] - 89*x[1118] - 90*x[1132] - 91*x[1145] - 92*x[1159] - 93*x[1173]
        - 94*x[1186] == 0)
    m.Equation(x[1716] - 16*x[126] - 17*x[132] - 18*x[140] - 19*x[149] - 20*x[158] - 21*x[167] - 22*x[176] - 23*x[187]
        - 24*x[200] - 25*x[214] - 26*x[228] - 27*x[243] - 28*x[259] - 29*x[275] - 30*x[291] - 31*x[308]
        - 32*x[324] - 33*x[340] - 34*x[356] == 0)
    m.Equation(x[1717] - 68*x[799] - 69*x[814] - 70*x[829] - 71*x[845] - 72*x[861] - 73*x[876] - 74*x[892] - 75*x[908]
        - 76*x[924] - 77*x[939] - 78*x[954] - 79*x[969] - 80*x[984] - 81*x[1000] - 82*x[1016] - 83*x[1032]
        - 84*x[1048] - 85*x[1063] - 86*x[1078] - 87*x[1092] - 88*x[1104] - 89*x[1117] - 90*x[1131]
        - 91*x[1144] - 92*x[1158] - 93*x[1172] - 94*x[1185] - 95*x[1198] - 96*x[1210] - 97*x[1222]
        - 98*x[1234] - 99*x[1246] - 100*x[1257] - 101*x[1267] - 102*x[1278] - 103*x[1288] - 104*x[1299]
        - 105*x[1309] == 0)
    m.Equation(x[1718] - 27*x[242] - 28*x[258] - 29*x[274] - 30*x[290] - 31*x[307] - 32*x[323] - 33*x[339] - 34*x[355]
        - 35*x[371] - 36*x[386] - 37*x[401] - 38*x[416] - 39*x[432] - 40*x[447] - 41*x[462] - 42*x[477]
        - 43*x[492] - 44*x[506] - 45*x[520] - 46*x[534] - 47*x[548] - 48*x[560] - 49*x[572] == 0)
    m.Equation(x[1719] - 69*x[813] - 70*x[828] - 71*x[844] - 72*x[860] - 73*x[875] - 74*x[891] - 75*x[907] - 76*x[923]
        - 77*x[938] - 78*x[953] - 79*x[968] - 80*x[983] - 81*x[999] - 82*x[1015] - 83*x[1031] - 84*x[1047] == 0)
    m.Equation(x[1720] - 89*x[1116] - 90*x[1130] - 91*x[1143] - 92*x[1157] - 93*x[1171] - 94*x[1184] - 95*x[1197]
        - 96*x[1209] - 97*x[1221] - 98*x[1233] - 99*x[1245] - 100*x[1256] - 101*x[1266] - 102*x[1277]
        - 103*x[1287] - 104*x[1298] - 105*x[1308] - 106*x[1318] - 107*x[1327] - 108*x[1335] - 109*x[1343]
        - 110*x[1351] - 111*x[1359] - 112*x[1367] - 113*x[1375] - 114*x[1384] - 115*x[1393] - 116*x[1401]
        - 117*x[1409] - 118*x[1415] - 119*x[1422] - 120*x[1429] - 121*x[1435] - 122*x[1441] - 123*x[1447]
        - 124*x[1453] - 125*x[1459] - 126*x[1464] - 127*x[1469] - 128*x[1475] - 129*x[1481] == 0)
    m.Equation(x[1721] - 54*x[626] - 55*x[636] - 56*x[646] - 57*x[658] - 58*x[670] - 59*x[682] - 60*x[695] - 61*x[707]
        - 62*x[720] - 63*x[732] - 64*x[744] - 65*x[757] - 66*x[770] - 67*x[784] - 68*x[798] - 69*x[812]
        - 70*x[827] - 71*x[843] - 72*x[859] == 0)
    m.Equation(x[1722] - 60*x[694] - 61*x[706] - 62*x[719] - 63*x[731] - 64*x[743] - 65*x[756] - 66*x[769] - 67*x[783]
        - 68*x[797] - 69*x[811] - 70*x[826] - 71*x[842] - 72*x[858] - 73*x[874] - 74*x[890] - 75*x[906]
        - 76*x[922] - 77*x[937] - 78*x[952] - 79*x[967] - 80*x[982] - 81*x[998] - 82*x[1014] - 83*x[1030]
        - 84*x[1046] - 85*x[1062] - 86*x[1077] - 87*x[1091] - 88*x[1103] - 89*x[1115] - 90*x[1129]
        - 91*x[1142] - 92*x[1156] - 93*x[1170] - 94*x[1183] - 95*x[1196] - 96*x[1208] - 97*x[1220]
        - 98*x[1232] - 99*x[1244] - 100*x[1255] - 101*x[1265] - 102*x[1276] - 103*x[1286] - 104*x[1297]
        - 105*x[1307] - 106*x[1317] - 107*x[1326] - 108*x[1334] - 109*x[1342] - 110*x[1350] - 111*x[1358]
        - 112*x[1366] - 113*x[1374] - 114*x[1383] - 115*x[1392] == 0)
    m.Equation(x[1723] - 94*x[1182] - 95*x[1195] - 96*x[1207] - 97*x[1219] - 98*x[1231] - 99*x[1243] - 100*x[1254]
        - 101*x[1264] - 102*x[1275] - 103*x[1285] - 104*x[1296] - 105*x[1306] - 106*x[1316] - 107*x[1325]
        - 108*x[1333] - 109*x[1341] - 110*x[1349] - 111*x[1357] - 112*x[1365] - 113*x[1373] - 114*x[1382]
        - 115*x[1391] - 116*x[1400] - 117*x[1408] == 0)
    m.Equation(x[1724] - 18*x[139] - 19*x[148] - 20*x[157] - 21*x[166] - 22*x[175] - 23*x[186] - 24*x[199] - 25*x[213]
        - 26*x[227] - 27*x[241] - 28*x[257] - 29*x[273] - 30*x[289] - 31*x[306] - 32*x[322] - 33*x[338]
        - 34*x[354] - 35*x[370] - 36*x[385] - 37*x[400] - 38*x[415] - 39*x[431] - 40*x[446] - 41*x[461]
        - 42*x[476] - 43*x[491] - 44*x[505] - 45*x[519] - 46*x[533] - 47*x[547] - 48*x[559] - 49*x[571]
        - 50*x[583] - 51*x[594] - 52*x[605] - 53*x[615] - 54*x[625] - 55*x[635] - 56*x[645] - 57*x[657]
        - 58*x[669] - 59*x[681] - 60*x[693] - 61*x[705] - 62*x[718] == 0)
    m.Equation(x[1725] - 92*x[1155] - 93*x[1169] - 94*x[1181] - 95*x[1194] - 96*x[1206] - 97*x[1218] - 98*x[1230]
        - 99*x[1242] - 100*x[1253] - 101*x[1263] - 102*x[1274] - 103*x[1284] - 104*x[1295] - 105*x[1305]
        - 106*x[1315] - 107*x[1324] == 0)
    m.Equation(x[1726] - 119*x[1421] - 120*x[1428] - 121*x[1434] - 122*x[1440] - 123*x[1446] - 124*x[1452]
        - 125*x[1458] - 126*x[1463] - 127*x[1468] - 128*x[1474] - 129*x[1480] - 130*x[1486] - 131*x[1492]
        - 132*x[1498] - 133*x[1502] - 134*x[1507] - 135*x[1512] - 136*x[1517] == 0)
    m.Equation(x[1727] - x[55] - 2*x[59] - 3*x[63] - 4*x[67] - 5*x[71] - 6*x[75] - 7*x[80] - 8*x[85] - 9*x[90]
        - 10*x[95] - 11*x[100] - 12*x[105] - 13*x[110] - 14*x[115] - 15*x[120] - 16*x[125] - 17*x[131]
        - 18*x[138] - 19*x[147] - 20*x[156] - 21*x[165] - 22*x[174] - 23*x[185] - 24*x[198] - 25*x[212]
        - 26*x[226] - 27*x[240] - 28*x[256] - 29*x[272] - 30*x[288] - 31*x[305] == 0)
    m.Equation(x[1728] - 144*x[1548] - 145*x[1552] - 146*x[1556] - 147*x[1560] - 148*x[1564] - 149*x[1569]
        - 150*x[1574] - 151*x[1579] - 152*x[1585] - 153*x[1591] - 154*x[1597] - 155*x[1603] - 156*x[1609]
        - 157*x[1614] - 158*x[1619] - 159*x[1624] - 160*x[1629] - 161*x[1633] - 162*x[1637] - 163*x[1641]
        - 164*x[1645] - 165*x[1649] - 166*x[1652] - 167*x[1655] - 168*x[1658] - 169*x[1661] - 170*x[1664]
        - 171*x[1667] - 172*x[1670] == 0)
    m.Equation(x[1729] - 24*x[197] - 25*x[211] - 26*x[225] - 27*x[239] - 28*x[255] - 29*x[271] - 30*x[287] - 31*x[304]
        - 32*x[321] - 33*x[337] - 34*x[353] - 35*x[369] - 36*x[384] - 37*x[399] - 38*x[414] - 39*x[430]
        - 40*x[445] - 41*x[460] - 42*x[475] - 43*x[490] - 44*x[504] - 45*x[518] - 46*x[532] - 47*x[546]
        - 48*x[558] - 49*x[570] - 50*x[582] - 51*x[593] - 52*x[604] - 53*x[614] - 54*x[624] - 55*x[634]
        - 56*x[644] - 57*x[656] - 58*x[668] - 59*x[680] - 60*x[692] == 0)
    m.Equation(x[1730] - 19*x[146] - 20*x[155] - 21*x[164] - 22*x[173] - 23*x[184] - 24*x[196] - 25*x[210] - 26*x[224]
        - 27*x[238] - 28*x[254] - 29*x[270] - 30*x[286] - 31*x[303] - 32*x[320] - 33*x[336] - 34*x[352]
        - 35*x[368] - 36*x[383] - 37*x[398] - 38*x[413] - 39*x[429] - 40*x[444] - 41*x[459] - 42*x[474]
        - 43*x[489] - 44*x[503] - 45*x[517] - 46*x[531] - 47*x[545] == 0)
    m.Equation(x[1731] - 134*x[1506] - 135*x[1511] - 136*x[1516] - 137*x[1521] - 138*x[1525] - 139*x[1529]
        - 140*x[1534] - 141*x[1538] - 142*x[1541] - 143*x[1544] - 144*x[1547] - 145*x[1551] - 146*x[1555]
        - 147*x[1559] - 148*x[1563] - 149*x[1568] - 150*x[1573] - 151*x[1578] - 152*x[1584] - 153*x[1590]
        - 154*x[1596] - 155*x[1602] - 156*x[1608] == 0)
    m.Equation(x[1732] - 131*x[1491] - 132*x[1497] - 133*x[1501] - 134*x[1505] - 135*x[1510] - 136*x[1515]
        - 137*x[1520] - 138*x[1524] - 139*x[1528] - 140*x[1533] == 0)
    m.Equation(x[1733] - 24*x[195] - 25*x[209] - 26*x[223] - 27*x[237] - 28*x[253] - 29*x[269] - 30*x[285] - 31*x[302]
        - 32*x[319] - 33*x[335] - 34*x[351] - 35*x[367] - 36*x[382] - 37*x[397] - 38*x[412] - 39*x[428]
        - 40*x[443] - 41*x[458] - 42*x[473] - 43*x[488] - 44*x[502] - 45*x[516] - 46*x[530] - 47*x[544]
        - 48*x[557] - 49*x[569] - 50*x[581] - 51*x[592] - 52*x[603] - 53*x[613] - 54*x[623] == 0)
    m.Equation(x[1734] - 57*x[655] - 58*x[667] - 59*x[679] - 60*x[691] - 61*x[704] - 62*x[717] - 63*x[730] - 64*x[742]
        - 65*x[755] - 66*x[768] - 67*x[782] - 68*x[796] - 69*x[810] - 70*x[825] == 0)
    m.Equation(x[1735] - 28*x[252] - 29*x[268] - 30*x[284] - 31*x[301] - 32*x[318] - 33*x[334] - 34*x[350] - 35*x[366]
        - 36*x[381] - 37*x[396] - 38*x[411] - 39*x[427] - 40*x[442] - 41*x[457] - 42*x[472] - 43*x[487]
        - 44*x[501] - 45*x[515] - 46*x[529] - 47*x[543] - 48*x[556] - 49*x[568] - 50*x[580] - 51*x[591]
        - 52*x[602] - 53*x[612] - 54*x[622] - 55*x[633] - 56*x[643] - 57*x[654] - 58*x[666] - 59*x[678]
        - 60*x[690] - 61*x[703] - 62*x[716] - 63*x[729] - 64*x[741] - 65*x[754] - 66*x[767] - 67*x[781]
        - 68*x[795] - 69*x[809] - 70*x[824] - 71*x[841] - 72*x[857] - 73*x[873] - 74*x[889] - 75*x[905]
        - 76*x[921] - 77*x[936] - 78*x[951] - 79*x[966] - 80*x[981] - 81*x[997] - 82*x[1013] - 83*x[1029]
        - 84*x[1045] == 0)
    m.Equation(x[1736] - 128*x[1473] - 129*x[1479] - 130*x[1485] - 131*x[1490] - 132*x[1496] - 133*x[1500]
        - 134*x[1504] - 135*x[1509] - 136*x[1514] - 137*x[1519] - 138*x[1523] - 139*x[1527] - 140*x[1532]
        - 141*x[1537] == 0)
    m.Equation(x[1737] - 22*x[172] - 23*x[183] - 24*x[194] - 25*x[208] - 26*x[222] - 27*x[236] - 28*x[251] - 29*x[267]
        - 30*x[283] - 31*x[300] - 32*x[317] - 33*x[333] - 34*x[349] - 35*x[365] - 36*x[380] - 37*x[395]
        - 38*x[410] - 39*x[426] == 0)
    m.Equation(x[1738] - 104*x[1294] - 105*x[1304] - 106*x[1314] - 107*x[1323] - 108*x[1332] - 109*x[1340]
        - 110*x[1348] - 111*x[1356] - 112*x[1364] - 113*x[1372] - 114*x[1381] - 115*x[1390] - 116*x[1399]
        - 117*x[1407] - 118*x[1414] - 119*x[1420] - 120*x[1427] - 121*x[1433] - 122*x[1439] - 123*x[1445]
        - 124*x[1451] - 125*x[1457] == 0)
    m.Equation(x[1739] - 81*x[996] - 82*x[1012] - 83*x[1028] - 84*x[1044] - 85*x[1061] - 86*x[1076] - 87*x[1090]
        - 88*x[1102] - 89*x[1114] - 90*x[1128] - 91*x[1141] - 92*x[1154] - 93*x[1168] == 0)
    m.Equation(x[1740] - 57*x[653] - 58*x[665] - 59*x[677] - 60*x[689] - 61*x[702] - 62*x[715] - 63*x[728] - 64*x[740]
        - 65*x[753] - 66*x[766] - 67*x[780] - 68*x[794] - 69*x[808] - 70*x[823] - 71*x[840] == 0)
    m.Equation(x[1741] - 64*x[739] - 65*x[752] - 66*x[765] - 67*x[779] - 68*x[793] - 69*x[807] - 70*x[822] - 71*x[839]
        - 72*x[856] - 73*x[872] - 74*x[888] - 75*x[904] - 76*x[920] - 77*x[935] - 78*x[950] - 79*x[965]
        - 80*x[980] - 81*x[995] - 82*x[1011] - 83*x[1027] - 84*x[1043] - 85*x[1060] - 86*x[1075]
        - 87*x[1089] - 88*x[1101] - 89*x[1113] - 90*x[1127] - 91*x[1140] - 92*x[1153] - 93*x[1167]
        - 94*x[1180] - 95*x[1193] - 96*x[1205] - 97*x[1217] - 98*x[1229] - 99*x[1241] - 100*x[1252]
        - 101*x[1262] - 102*x[1273] == 0)
    m.Equation(x[1742] - 23*x[182] - 24*x[193] - 25*x[207] - 26*x[221] - 27*x[235] - 28*x[250] - 29*x[266] - 30*x[282]
        - 31*x[299] - 32*x[316] - 33*x[332] - 34*x[348] - 35*x[364] - 36*x[379] - 37*x[394] - 38*x[409]
        - 39*x[425] - 40*x[441] - 41*x[456] - 42*x[471] - 43*x[486] - 44*x[500] - 45*x[514] - 46*x[528]
        - 47*x[542] - 48*x[555] - 49*x[567] - 50*x[579] - 51*x[590] - 52*x[601] - 53*x[611] - 54*x[621]
        - 55*x[632] - 56*x[642] - 57*x[652] - 58*x[664] - 59*x[676] - 60*x[688] - 61*x[701] - 62*x[714]
        - 63*x[727] - 64*x[738] - 65*x[751] - 66*x[764] - 67*x[778] - 68*x[792] - 69*x[806] - 70*x[821]
        - 71*x[838] - 72*x[855] - 73*x[871] - 74*x[887] - 75*x[903] - 76*x[919] == 0)
    m.Equation(x[1743] - 85*x[1059] - 86*x[1074] - 87*x[1088] - 88*x[1100] - 89*x[1112] - 90*x[1126] - 91*x[1139]
        - 92*x[1152] - 93*x[1166] - 94*x[1179] - 95*x[1192] - 96*x[1204] - 97*x[1216] - 98*x[1228]
        - 99*x[1240] - 100*x[1251] - 101*x[1261] - 102*x[1272] - 103*x[1283] - 104*x[1293] == 0)
    m.Equation(x[1744] - 149*x[1567] - 150*x[1572] - 151*x[1577] - 152*x[1583] - 153*x[1589] - 154*x[1595]
        - 155*x[1601] - 156*x[1607] - 157*x[1613] - 158*x[1618] - 159*x[1623] - 160*x[1628] == 0)
    m.Equation(x[1745] - 71*x[837] - 72*x[854] - 73*x[870] - 74*x[886] - 75*x[902] - 76*x[918] - 77*x[934] - 78*x[949]
        - 79*x[964] - 80*x[979] - 81*x[994] - 82*x[1010] - 83*x[1026] - 84*x[1042] - 85*x[1058]
        - 86*x[1073] - 87*x[1087] - 88*x[1099] - 89*x[1111] - 90*x[1125] - 91*x[1138] - 92*x[1151]
        - 93*x[1165] - 94*x[1178] - 95*x[1191] - 96*x[1203] - 97*x[1215] - 98*x[1227] - 99*x[1239]
        - 100*x[1250] - 101*x[1260] - 102*x[1271] - 103*x[1282] - 104*x[1292] - 105*x[1303] - 106*x[1313]
        - 107*x[1322] - 108*x[1331] - 109*x[1339] - 110*x[1347] - 111*x[1355] - 112*x[1363] - 113*x[1371]
        - 114*x[1380] - 115*x[1389] - 116*x[1398] - 117*x[1406] == 0)
    m.Equation(x[1746] - 152*x[1582] - 153*x[1588] - 154*x[1594] - 155*x[1600] - 156*x[1606] - 157*x[1612]
        - 158*x[1617] - 159*x[1622] - 160*x[1627] - 161*x[1632] - 162*x[1636] - 163*x[1640] - 164*x[1644]
        - 165*x[1648] == 0)
    m.Equation(x[1747] - 71*x[836] - 72*x[853] - 73*x[869] - 74*x[885] - 75*x[901] - 76*x[917] - 77*x[933] - 78*x[948]
        - 79*x[963] - 80*x[978] - 81*x[993] - 82*x[1009] - 83*x[1025] - 84*x[1041] - 85*x[1057]
        - 86*x[1072] - 87*x[1086] - 88*x[1098] - 89*x[1110] - 90*x[1124] - 91*x[1137] - 92*x[1150]
        - 93*x[1164] - 94*x[1177] - 95*x[1190] - 96*x[1202] - 97*x[1214] - 98*x[1226] - 99*x[1238] == 0)
    m.Equation(x[1748] - 62*x[713] - 63*x[726] - 64*x[737] - 65*x[750] - 66*x[763] - 67*x[777] - 68*x[791] - 69*x[805]
        - 70*x[820] - 71*x[835] - 72*x[852] - 73*x[868] - 74*x[884] - 75*x[900] - 76*x[916] - 77*x[932]
        - 78*x[947] - 79*x[962] - 80*x[977] - 81*x[992] - 82*x[1008] - 83*x[1024] - 84*x[1040]
        - 85*x[1056] - 86*x[1071] - 87*x[1085] - 88*x[1097] - 89*x[1109] - 90*x[1123] - 91*x[1136]
        - 92*x[1149] - 93*x[1163] - 94*x[1176] - 95*x[1189] - 96*x[1201] - 97*x[1213] - 98*x[1225]
        - 99*x[1237] - 100*x[1249] == 0)
    m.Equation(x[1749] - 102*x[1270] - 103*x[1281] - 104*x[1291] - 105*x[1302] - 106*x[1312] - 107*x[1321]
        - 108*x[1330] - 109*x[1338] - 110*x[1346] - 111*x[1354] - 112*x[1362] - 113*x[1370] - 114*x[1379]
        - 115*x[1388] - 116*x[1397] - 117*x[1405] - 118*x[1413] - 119*x[1419] - 120*x[1426] == 0)
    m.Equation(x[1750] - 74*x[883] - 75*x[899] - 76*x[915] - 77*x[931] - 78*x[946] - 79*x[961] - 80*x[976] - 81*x[991]
        - 82*x[1007] - 83*x[1023] - 84*x[1039] - 85*x[1055] - 86*x[1070] - 87*x[1084] == 0)
    m.Equation(x[1751] - 140*x[1531] - 141*x[1536] - 142*x[1540] - 143*x[1543] - 144*x[1546] - 145*x[1550]
        - 146*x[1554] - 147*x[1558] - 148*x[1562] - 149*x[1566] - 150*x[1571] - 151*x[1576] - 152*x[1581]
        - 153*x[1587] - 154*x[1593] - 155*x[1599] - 156*x[1605] - 157*x[1611] - 158*x[1616] - 159*x[1621]
        - 160*x[1626] - 161*x[1631] - 162*x[1635] - 163*x[1639] - 164*x[1643] - 165*x[1647] - 166*x[1651]
        - 167*x[1654] - 168*x[1657] - 169*x[1660] - 170*x[1663] - 171*x[1666] - 172*x[1669] - 173*x[1672]
        - 174*x[1674] - 175*x[1676] - 176*x[1678] - 177*x[1680] - 178*x[1682] - 179*x[1684] - 180*x[1686] == 0)
    m.Equation(x[1752] - 7*x[79] - 8*x[84] - 9*x[89] - 10*x[94] - 11*x[99] - 12*x[104] - 13*x[109] - 14*x[114]
        - 15*x[119] - 16*x[124] - 17*x[130] - 18*x[137] - 19*x[145] - 20*x[154] - 21*x[163] - 22*x[171]
        - 23*x[181] - 24*x[192] - 25*x[206] - 26*x[220] - 27*x[234] - 28*x[249] - 29*x[265] - 30*x[281]
        - 31*x[298] - 32*x[315] - 33*x[331] - 34*x[347] - 35*x[363] - 36*x[378] - 37*x[393] - 38*x[408]
        - 39*x[424] - 40*x[440] - 41*x[455] - 42*x[470] - 43*x[485] - 44*x[499] - 45*x[513] - 46*x[527]
        - 47*x[541] - 48*x[554] - 49*x[566] - 50*x[578] - 51*x[589] - 52*x[600] - 53*x[610] - 54*x[620]
        - 55*x[631] - 56*x[641] - 57*x[651] - 58*x[663] - 59*x[675] - 60*x[687] - 61*x[700] - 62*x[712]
        - 63*x[725] == 0)
    m.Equation(x[1753] - 90*x[1122] - 91*x[1135] - 92*x[1148] - 93*x[1162] - 94*x[1175] - 95*x[1188] - 96*x[1200]
        - 97*x[1212] - 98*x[1224] - 99*x[1236] - 100*x[1248] - 101*x[1259] - 102*x[1269] - 103*x[1280]
        - 104*x[1290] - 105*x[1301] - 106*x[1311] - 107*x[1320] - 108*x[1329] - 109*x[1337] - 110*x[1345]
        - 111*x[1353] - 112*x[1361] - 113*x[1369] - 114*x[1378] - 115*x[1387] - 116*x[1396] - 117*x[1404]
        - 118*x[1412] - 119*x[1418] - 120*x[1425] - 121*x[1432] - 122*x[1438] - 123*x[1444] - 124*x[1450]
        - 125*x[1456] - 126*x[1462] - 127*x[1467] - 128*x[1472] - 129*x[1478] - 130*x[1484] - 131*x[1489]
        - 132*x[1495] == 0)
    m.Equation(x[1754] - x[54] - 2*x[58] - 3*x[62] - 4*x[66] - 5*x[70] - 6*x[74] - 7*x[78] - 8*x[83] - 9*x[88]
        - 10*x[93] - 11*x[98] - 12*x[103] - 13*x[108] - 14*x[113] - 15*x[118] - 16*x[123] - 17*x[129]
        - 18*x[136] - 19*x[144] - 20*x[153] - 21*x[162] - 22*x[170] - 23*x[180] - 24*x[191] - 25*x[205]
        - 26*x[219] - 27*x[233] - 28*x[248] - 29*x[264] - 30*x[280] - 31*x[297] - 32*x[314] - 33*x[330]
        - 34*x[346] - 35*x[362] - 36*x[377] - 37*x[392] - 38*x[407] - 39*x[423] - 40*x[439] == 0)
    m.Equation(x[1755] - 39*x[422] - 40*x[438] - 41*x[454] - 42*x[469] - 43*x[484] - 44*x[498] - 45*x[512] - 46*x[526]
        - 47*x[540] - 48*x[553] - 49*x[565] - 50*x[577] - 51*x[588] - 52*x[599] - 53*x[609] - 54*x[619]
        - 55*x[630] - 56*x[640] - 57*x[650] - 58*x[662] - 59*x[674] - 60*x[686] - 61*x[699] - 62*x[711]
        - 63*x[724] - 64*x[736] - 65*x[749] - 66*x[762] - 67*x[776] - 68*x[790] - 69*x[804] - 70*x[819]
        - 71*x[834] - 72*x[851] - 73*x[867] - 74*x[882] - 75*x[898] - 76*x[914] - 77*x[930] - 78*x[945]
        - 79*x[960] - 80*x[975] - 81*x[990] - 82*x[1006] - 83*x[1022] - 84*x[1038] - 85*x[1054]
        - 86*x[1069] - 87*x[1083] == 0)
    m.Equation(x[1756] - 67*x[775] - 68*x[789] - 69*x[803] - 70*x[818] - 71*x[833] - 72*x[850] - 73*x[866] - 74*x[881]
        - 75*x[897] - 76*x[913] - 77*x[929] - 78*x[944] - 79*x[959] - 80*x[974] - 81*x[989] - 82*x[1005]
        - 83*x[1021] - 84*x[1037] - 85*x[1053] - 86*x[1068] == 0)
    m.Equation(x[1757] - 65*x[748] - 66*x[761] - 67*x[774] - 68*x[788] - 69*x[802] - 70*x[817] - 71*x[832] - 72*x[849]
        - 73*x[865] - 74*x[880] - 75*x[896] - 76*x[912] - 77*x[928] - 78*x[943] - 79*x[958] - 80*x[973]
        - 81*x[988] - 82*x[1004] - 83*x[1020] - 84*x[1036] - 85*x[1052] - 86*x[1067] - 87*x[1082]
        - 88*x[1096] - 89*x[1108] - 90*x[1121] - 91*x[1134] - 92*x[1147] - 93*x[1161] == 0)
    m.Equation(x[0] - x[1708] >= -30)
    m.Equation(x[1] - x[1709] >= -71)
    m.Equation(x[2] - x[1710] >= -22)
    m.Equation(x[3] - x[1711] >= -17)
    m.Equation(x[4] - x[1712] >= -113)
    m.Equation(x[5] - x[1713] >= -24)
    m.Equation(x[6] - x[1714] >= 0)
    m.Equation(x[7] - x[1715] >= -40)
    m.Equation(x[8] - x[1716] >= -16)
    m.Equation(x[9] - x[1717] >= -68)
    m.Equation(x[10] - x[1718] >= -27)
    m.Equation(x[11] - x[1719] >= -69)
    m.Equation(x[12] - x[1720] >= -89)
    m.Equation(x[13] - x[1721] >= -54)
    m.Equation(x[14] - x[1722] >= -60)
    m.Equation(x[15] - x[1723] >= -94)
    m.Equation(x[16] - x[1724] >= -18)
    m.Equation(x[17] - x[1725] >= -92)
    m.Equation(x[18] - x[1726] >= -119)
    m.Equation(x[19] - x[1727] >= 0)
    m.Equation(x[20] - x[1728] >= -144)
    m.Equation(x[21] - x[1729] >= -24)
    m.Equation(x[22] - x[1730] >= -19)
    m.Equation(x[23] - x[1731] >= -134)
    m.Equation(x[24] - x[1732] >= -131)
    m.Equation(x[25] - x[1733] >= -24)
    m.Equation(x[26] - x[1734] >= -57)
    m.Equation(x[27] - x[1735] >= -28)
    m.Equation(x[28] - x[1736] >= -128)
    m.Equation(x[29] - x[1737] >= -22)
    m.Equation(x[30] - x[1738] >= -104)
    m.Equation(x[31] - x[1739] >= -81)
    m.Equation(x[32] - x[1740] >= -57)
    m.Equation(x[33] - x[1741] >= -64)
    m.Equation(x[34] - x[1742] >= -23)
    m.Equation(x[35] - x[1743] >= -85)
    m.Equation(x[36] - x[1744] >= -149)
    m.Equation(x[37] - x[1745] >= -71)
    m.Equation(x[38] - x[1746] >= -152)
    m.Equation(x[39] - x[1747] >= -71)
    m.Equation(x[40] - x[1748] >= -62)
    m.Equation(x[41] - x[1749] >= -102)
    m.Equation(x[42] - x[1750] >= -74)
    m.Equation(x[43] - x[1751] >= -140)
    m.Equation(x[44] - x[1752] >= -7)
    m.Equation(x[45] - x[1753] >= -90)
    m.Equation(x[46] - x[1754] >= 0)
    m.Equation(x[47] - x[1755] >= -39)
    m.Equation(x[48] - x[1756] >= -67)
    m.Equation(x[49] - x[1757] >= -65)
    m.Equation(x[295] + x[312] + x[328] + x[344] + x[360] + x[375] + x[390] + x[405] + x[420] + x[436] + x[452]
        + x[467] + x[482] + x[496] + x[510] + x[524] + x[538] + x[551] + x[563] + x[575] + x[586] + x[597] == 1)
    m.Equation(x[847] + x[863] + x[878] + x[894] + x[910] + x[926] + x[941] + x[956] + x[971] + x[986] + x[1002]
        + x[1018] + x[1034] + x[1050] + x[1065] + x[1080] + x[1094] + x[1106] + x[1119] == 1)
    m.Equation(x[178] + x[189] + x[203] + x[217] + x[231] + x[246] + x[262] + x[278] + x[294] + x[311] + x[327]
        + x[343] + x[359] + x[374] + x[389] + x[404] + x[419] + x[435] + x[451] + x[466] + x[481] + x[495]
        + x[509] + x[523] + x[537] + x[550] + x[562] + x[574] + x[585] + x[596] + x[607] + x[617] + x[628]
        + x[638] + x[648] + x[660] + x[672] + x[684] + x[697] + x[709] + x[722] + x[734] + x[746] + x[759]
        + x[772] + x[786] == 1)
    m.Equation(x[134] + x[142] + x[151] + x[160] + x[168] + x[177] + x[188] + x[202] + x[216] + x[230] + x[245]
        + x[261] + x[277] + x[293] + x[310] + x[326] + x[342] + x[358] + x[373] + x[388] + x[403] + x[418]
        + x[434] + x[450] + x[465] + x[480] == 1)
    m.Equation(x[1376] + x[1385] + x[1394] + x[1402] + x[1410] + x[1416] + x[1423] + x[1430] + x[1436] + x[1442]
        + x[1448] + x[1454] + x[1460] + x[1465] + x[1470] + x[1476] + x[1482] + x[1487] + x[1493] == 1)
    m.Equation(x[201] + x[215] + x[229] + x[244] + x[260] + x[276] + x[292] + x[309] + x[325] + x[341] + x[357]
        + x[372] + x[387] + x[402] + x[417] + x[433] + x[449] + x[464] + x[479] + x[494] + x[508] + x[522]
        + x[536] == 1)
    m.Equation(x[52] + x[56] + x[60] + x[64] + x[68] + x[72] + x[76] + x[81] + x[86] + x[91] + x[96] + x[101] + x[106]
        + x[111] + x[116] + x[121] + x[127] + x[133] + x[141] + x[150] + x[159] == 1)
    m.Equation(x[448] + x[463] + x[478] + x[493] + x[507] + x[521] + x[535] + x[549] + x[561] + x[573] + x[584]
        + x[595] + x[606] + x[616] + x[627] + x[637] + x[647] + x[659] + x[671] + x[683] + x[696] + x[708]
        + x[721] + x[733] + x[745] + x[758] + x[771] + x[785] + x[800] + x[815] + x[830] + x[846] + x[862]
        + x[877] + x[893] + x[909] + x[925] + x[940] + x[955] + x[970] + x[985] + x[1001] + x[1017]
        + x[1033] + x[1049] + x[1064] + x[1079] + x[1093] + x[1105] + x[1118] + x[1132] + x[1145]
        + x[1159] + x[1173] + x[1186] == 1)
    m.Equation(x[126] + x[132] + x[140] + x[149] + x[158] + x[167] + x[176] + x[187] + x[200] + x[214] + x[228]
        + x[243] + x[259] + x[275] + x[291] + x[308] + x[324] + x[340] + x[356] == 1)
    m.Equation(x[799] + x[814] + x[829] + x[845] + x[861] + x[876] + x[892] + x[908] + x[924] + x[939] + x[954]
        + x[969] + x[984] + x[1000] + x[1016] + x[1032] + x[1048] + x[1063] + x[1078] + x[1092] + x[1104]
        + x[1117] + x[1131] + x[1144] + x[1158] + x[1172] + x[1185] + x[1198] + x[1210] + x[1222]
        + x[1234] + x[1246] + x[1257] + x[1267] + x[1278] + x[1288] + x[1299] + x[1309] == 1)
    m.Equation(x[242] + x[258] + x[274] + x[290] + x[307] + x[323] + x[339] + x[355] + x[371] + x[386] + x[401]
        + x[416] + x[432] + x[447] + x[462] + x[477] + x[492] + x[506] + x[520] + x[534] + x[548] + x[560]
        + x[572] == 1)
    m.Equation(x[813] + x[828] + x[844] + x[860] + x[875] + x[891] + x[907] + x[923] + x[938] + x[953] + x[968]
        + x[983] + x[999] + x[1015] + x[1031] + x[1047] == 1)
    m.Equation(x[1116] + x[1130] + x[1143] + x[1157] + x[1171] + x[1184] + x[1197] + x[1209] + x[1221] + x[1233]
        + x[1245] + x[1256] + x[1266] + x[1277] + x[1287] + x[1298] + x[1308] + x[1318] + x[1327]
        + x[1335] + x[1343] + x[1351] + x[1359] + x[1367] + x[1375] + x[1384] + x[1393] + x[1401]
        + x[1409] + x[1415] + x[1422] + x[1429] + x[1435] + x[1441] + x[1447] + x[1453] + x[1459]
        + x[1464] + x[1469] + x[1475] + x[1481] == 1)
    m.Equation(x[626] + x[636] + x[646] + x[658] + x[670] + x[682] + x[695] + x[707] + x[720] + x[732] + x[744]
        + x[757] + x[770] + x[784] + x[798] + x[812] + x[827] + x[843] + x[859] == 1)
    m.Equation(x[694] + x[706] + x[719] + x[731] + x[743] + x[756] + x[769] + x[783] + x[797] + x[811] + x[826]
        + x[842] + x[858] + x[874] + x[890] + x[906] + x[922] + x[937] + x[952] + x[967] + x[982] + x[998]
        + x[1014] + x[1030] + x[1046] + x[1062] + x[1077] + x[1091] + x[1103] + x[1115] + x[1129]
        + x[1142] + x[1156] + x[1170] + x[1183] + x[1196] + x[1208] + x[1220] + x[1232] + x[1244]
        + x[1255] + x[1265] + x[1276] + x[1286] + x[1297] + x[1307] + x[1317] + x[1326] + x[1334]
        + x[1342] + x[1350] + x[1358] + x[1366] + x[1374] + x[1383] + x[1392] == 1)
    m.Equation(x[1182] + x[1195] + x[1207] + x[1219] + x[1231] + x[1243] + x[1254] + x[1264] + x[1275] + x[1285]
        + x[1296] + x[1306] + x[1316] + x[1325] + x[1333] + x[1341] + x[1349] + x[1357] + x[1365]
        + x[1373] + x[1382] + x[1391] + x[1400] + x[1408] == 1)
    m.Equation(x[139] + x[148] + x[157] + x[166] + x[175] + x[186] + x[199] + x[213] + x[227] + x[241] + x[257]
        + x[273] + x[289] + x[306] + x[322] + x[338] + x[354] + x[370] + x[385] + x[400] + x[415] + x[431]
        + x[446] + x[461] + x[476] + x[491] + x[505] + x[519] + x[533] + x[547] + x[559] + x[571] + x[583]
        + x[594] + x[605] + x[615] + x[625] + x[635] + x[645] + x[657] + x[669] + x[681] + x[693] + x[705]
        + x[718] == 1)
    m.Equation(x[1155] + x[1169] + x[1181] + x[1194] + x[1206] + x[1218] + x[1230] + x[1242] + x[1253] + x[1263]
        + x[1274] + x[1284] + x[1295] + x[1305] + x[1315] + x[1324] == 1)
    m.Equation(x[1421] + x[1428] + x[1434] + x[1440] + x[1446] + x[1452] + x[1458] + x[1463] + x[1468] + x[1474]
        + x[1480] + x[1486] + x[1492] + x[1498] + x[1502] + x[1507] + x[1512] + x[1517] == 1)
    m.Equation(x[51] + x[55] + x[59] + x[63] + x[67] + x[71] + x[75] + x[80] + x[85] + x[90] + x[95] + x[100] + x[105]
        + x[110] + x[115] + x[120] + x[125] + x[131] + x[138] + x[147] + x[156] + x[165] + x[174] + x[185]
        + x[198] + x[212] + x[226] + x[240] + x[256] + x[272] + x[288] + x[305] == 1)
    m.Equation(x[1548] + x[1552] + x[1556] + x[1560] + x[1564] + x[1569] + x[1574] + x[1579] + x[1585] + x[1591]
        + x[1597] + x[1603] + x[1609] + x[1614] + x[1619] + x[1624] + x[1629] + x[1633] + x[1637]
        + x[1641] + x[1645] + x[1649] + x[1652] + x[1655] + x[1658] + x[1661] + x[1664] + x[1667]
        + x[1670] == 1)
    m.Equation(x[197] + x[211] + x[225] + x[239] + x[255] + x[271] + x[287] + x[304] + x[321] + x[337] + x[353]
        + x[369] + x[384] + x[399] + x[414] + x[430] + x[445] + x[460] + x[475] + x[490] + x[504] + x[518]
        + x[532] + x[546] + x[558] + x[570] + x[582] + x[593] + x[604] + x[614] + x[624] + x[634] + x[644]
        + x[656] + x[668] + x[680] + x[692] == 1)
    m.Equation(x[146] + x[155] + x[164] + x[173] + x[184] + x[196] + x[210] + x[224] + x[238] + x[254] + x[270]
        + x[286] + x[303] + x[320] + x[336] + x[352] + x[368] + x[383] + x[398] + x[413] + x[429] + x[444]
        + x[459] + x[474] + x[489] + x[503] + x[517] + x[531] + x[545] == 1)
    m.Equation(x[1506] + x[1511] + x[1516] + x[1521] + x[1525] + x[1529] + x[1534] + x[1538] + x[1541] + x[1544]
        + x[1547] + x[1551] + x[1555] + x[1559] + x[1563] + x[1568] + x[1573] + x[1578] + x[1584]
        + x[1590] + x[1596] + x[1602] + x[1608] == 1)
    m.Equation(x[1491] + x[1497] + x[1501] + x[1505] + x[1510] + x[1515] + x[1520] + x[1524] + x[1528] + x[1533] == 1)
    m.Equation(x[195] + x[209] + x[223] + x[237] + x[253] + x[269] + x[285] + x[302] + x[319] + x[335] + x[351]
        + x[367] + x[382] + x[397] + x[412] + x[428] + x[443] + x[458] + x[473] + x[488] + x[502] + x[516]
        + x[530] + x[544] + x[557] + x[569] + x[581] + x[592] + x[603] + x[613] + x[623] == 1)
    m.Equation(x[655] + x[667] + x[679] + x[691] + x[704] + x[717] + x[730] + x[742] + x[755] + x[768] + x[782]
        + x[796] + x[810] + x[825] == 1)
    m.Equation(x[252] + x[268] + x[284] + x[301] + x[318] + x[334] + x[350] + x[366] + x[381] + x[396] + x[411]
        + x[427] + x[442] + x[457] + x[472] + x[487] + x[501] + x[515] + x[529] + x[543] + x[556] + x[568]
        + x[580] + x[591] + x[602] + x[612] + x[622] + x[633] + x[643] + x[654] + x[666] + x[678] + x[690]
        + x[703] + x[716] + x[729] + x[741] + x[754] + x[767] + x[781] + x[795] + x[809] + x[824] + x[841]
        + x[857] + x[873] + x[889] + x[905] + x[921] + x[936] + x[951] + x[966] + x[981] + x[997]
        + x[1013] + x[1029] + x[1045] == 1)
    m.Equation(x[1473] + x[1479] + x[1485] + x[1490] + x[1496] + x[1500] + x[1504] + x[1509] + x[1514] + x[1519]
        + x[1523] + x[1527] + x[1532] + x[1537] == 1)
    m.Equation(x[172] + x[183] + x[194] + x[208] + x[222] + x[236] + x[251] + x[267] + x[283] + x[300] + x[317]
        + x[333] + x[349] + x[365] + x[380] + x[395] + x[410] + x[426] == 1)
    m.Equation(x[1294] + x[1304] + x[1314] + x[1323] + x[1332] + x[1340] + x[1348] + x[1356] + x[1364] + x[1372]
        + x[1381] + x[1390] + x[1399] + x[1407] + x[1414] + x[1420] + x[1427] + x[1433] + x[1439]
        + x[1445] + x[1451] + x[1457] == 1)
    m.Equation(x[996] + x[1012] + x[1028] + x[1044] + x[1061] + x[1076] + x[1090] + x[1102] + x[1114] + x[1128]
        + x[1141] + x[1154] + x[1168] == 1)
    m.Equation(x[653] + x[665] + x[677] + x[689] + x[702] + x[715] + x[728] + x[740] + x[753] + x[766] + x[780]
        + x[794] + x[808] + x[823] + x[840] == 1)
    m.Equation(x[739] + x[752] + x[765] + x[779] + x[793] + x[807] + x[822] + x[839] + x[856] + x[872] + x[888]
        + x[904] + x[920] + x[935] + x[950] + x[965] + x[980] + x[995] + x[1011] + x[1027] + x[1043]
        + x[1060] + x[1075] + x[1089] + x[1101] + x[1113] + x[1127] + x[1140] + x[1153] + x[1167]
        + x[1180] + x[1193] + x[1205] + x[1217] + x[1229] + x[1241] + x[1252] + x[1262] + x[1273] == 1)
    m.Equation(x[182] + x[193] + x[207] + x[221] + x[235] + x[250] + x[266] + x[282] + x[299] + x[316] + x[332]
        + x[348] + x[364] + x[379] + x[394] + x[409] + x[425] + x[441] + x[456] + x[471] + x[486] + x[500]
        + x[514] + x[528] + x[542] + x[555] + x[567] + x[579] + x[590] + x[601] + x[611] + x[621] + x[632]
        + x[642] + x[652] + x[664] + x[676] + x[688] + x[701] + x[714] + x[727] + x[738] + x[751] + x[764]
        + x[778] + x[792] + x[806] + x[821] + x[838] + x[855] + x[871] + x[887] + x[903] + x[919] == 1)
    m.Equation(x[1059] + x[1074] + x[1088] + x[1100] + x[1112] + x[1126] + x[1139] + x[1152] + x[1166] + x[1179]
        + x[1192] + x[1204] + x[1216] + x[1228] + x[1240] + x[1251] + x[1261] + x[1272] + x[1283]
        + x[1293] == 1)
    m.Equation(x[1567] + x[1572] + x[1577] + x[1583] + x[1589] + x[1595] + x[1601] + x[1607] + x[1613] + x[1618]
        + x[1623] + x[1628] == 1)
    m.Equation(x[837] + x[854] + x[870] + x[886] + x[902] + x[918] + x[934] + x[949] + x[964] + x[979] + x[994]
        + x[1010] + x[1026] + x[1042] + x[1058] + x[1073] + x[1087] + x[1099] + x[1111] + x[1125]
        + x[1138] + x[1151] + x[1165] + x[1178] + x[1191] + x[1203] + x[1215] + x[1227] + x[1239]
        + x[1250] + x[1260] + x[1271] + x[1282] + x[1292] + x[1303] + x[1313] + x[1322] + x[1331]
        + x[1339] + x[1347] + x[1355] + x[1363] + x[1371] + x[1380] + x[1389] + x[1398] + x[1406] == 1)
    m.Equation(x[1582] + x[1588] + x[1594] + x[1600] + x[1606] + x[1612] + x[1617] + x[1622] + x[1627] + x[1632]
        + x[1636] + x[1640] + x[1644] + x[1648] == 1)
    m.Equation(x[836] + x[853] + x[869] + x[885] + x[901] + x[917] + x[933] + x[948] + x[963] + x[978] + x[993]
        + x[1009] + x[1025] + x[1041] + x[1057] + x[1072] + x[1086] + x[1098] + x[1110] + x[1124]
        + x[1137] + x[1150] + x[1164] + x[1177] + x[1190] + x[1202] + x[1214] + x[1226] + x[1238] == 1)
    m.Equation(x[713] + x[726] + x[737] + x[750] + x[763] + x[777] + x[791] + x[805] + x[820] + x[835] + x[852]
        + x[868] + x[884] + x[900] + x[916] + x[932] + x[947] + x[962] + x[977] + x[992] + x[1008]
        + x[1024] + x[1040] + x[1056] + x[1071] + x[1085] + x[1097] + x[1109] + x[1123] + x[1136]
        + x[1149] + x[1163] + x[1176] + x[1189] + x[1201] + x[1213] + x[1225] + x[1237] + x[1249] == 1)
    m.Equation(x[1270] + x[1281] + x[1291] + x[1302] + x[1312] + x[1321] + x[1330] + x[1338] + x[1346] + x[1354]
        + x[1362] + x[1370] + x[1379] + x[1388] + x[1397] + x[1405] + x[1413] + x[1419] + x[1426] == 1)
    m.Equation(x[883] + x[899] + x[915] + x[931] + x[946] + x[961] + x[976] + x[991] + x[1007] + x[1023] + x[1039]
        + x[1055] + x[1070] + x[1084] == 1)
    m.Equation(x[1531] + x[1536] + x[1540] + x[1543] + x[1546] + x[1550] + x[1554] + x[1558] + x[1562] + x[1566]
        + x[1571] + x[1576] + x[1581] + x[1587] + x[1593] + x[1599] + x[1605] + x[1611] + x[1616]
        + x[1621] + x[1626] + x[1631] + x[1635] + x[1639] + x[1643] + x[1647] + x[1651] + x[1654]
        + x[1657] + x[1660] + x[1663] + x[1666] + x[1669] + x[1672] + x[1674] + x[1676] + x[1678]
        + x[1680] + x[1682] + x[1684] + x[1686] == 1)
    m.Equation(x[79] + x[84] + x[89] + x[94] + x[99] + x[104] + x[109] + x[114] + x[119] + x[124] + x[130] + x[137]
        + x[145] + x[154] + x[163] + x[171] + x[181] + x[192] + x[206] + x[220] + x[234] + x[249] + x[265]
        + x[281] + x[298] + x[315] + x[331] + x[347] + x[363] + x[378] + x[393] + x[408] + x[424] + x[440]
        + x[455] + x[470] + x[485] + x[499] + x[513] + x[527] + x[541] + x[554] + x[566] + x[578] + x[589]
        + x[600] + x[610] + x[620] + x[631] + x[641] + x[651] + x[663] + x[675] + x[687] + x[700] + x[712]
        + x[725] == 1)
    m.Equation(x[1122] + x[1135] + x[1148] + x[1162] + x[1175] + x[1188] + x[1200] + x[1212] + x[1224] + x[1236]
        + x[1248] + x[1259] + x[1269] + x[1280] + x[1290] + x[1301] + x[1311] + x[1320] + x[1329]
        + x[1337] + x[1345] + x[1353] + x[1361] + x[1369] + x[1378] + x[1387] + x[1396] + x[1404]
        + x[1412] + x[1418] + x[1425] + x[1432] + x[1438] + x[1444] + x[1450] + x[1456] + x[1462]
        + x[1467] + x[1472] + x[1478] + x[1484] + x[1489] + x[1495] == 1)
    m.Equation(x[50] + x[54] + x[58] + x[62] + x[66] + x[70] + x[74] + x[78] + x[83] + x[88] + x[93] + x[98] + x[103]
        + x[108] + x[113] + x[118] + x[123] + x[129] + x[136] + x[144] + x[153] + x[162] + x[170] + x[180]
        + x[191] + x[205] + x[219] + x[233] + x[248] + x[264] + x[280] + x[297] + x[314] + x[330] + x[346]
        + x[362] + x[377] + x[392] + x[407] + x[423] + x[439] == 1)
    m.Equation(x[422] + x[438] + x[454] + x[469] + x[484] + x[498] + x[512] + x[526] + x[540] + x[553] + x[565]
        + x[577] + x[588] + x[599] + x[609] + x[619] + x[630] + x[640] + x[650] + x[662] + x[674] + x[686]
        + x[699] + x[711] + x[724] + x[736] + x[749] + x[762] + x[776] + x[790] + x[804] + x[819] + x[834]
        + x[851] + x[867] + x[882] + x[898] + x[914] + x[930] + x[945] + x[960] + x[975] + x[990]
        + x[1006] + x[1022] + x[1038] + x[1054] + x[1069] + x[1083] == 1)
    m.Equation(x[775] + x[789] + x[803] + x[818] + x[833] + x[850] + x[866] + x[881] + x[897] + x[913] + x[929]
        + x[944] + x[959] + x[974] + x[989] + x[1005] + x[1021] + x[1037] + x[1053] + x[1068] == 1)
    m.Equation(x[748] + x[761] + x[774] + x[788] + x[802] + x[817] + x[832] + x[849] + x[865] + x[880] + x[896]
        + x[912] + x[928] + x[943] + x[958] + x[973] + x[988] + x[1004] + x[1020] + x[1036] + x[1052]
        + x[1067] + x[1082] + x[1096] + x[1108] + x[1121] + x[1134] + x[1147] + x[1161] == 1)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
