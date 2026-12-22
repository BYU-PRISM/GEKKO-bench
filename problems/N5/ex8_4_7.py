"""ex8_4_7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  62 variables (0 integer), 40 equations, 0 slacks
Model:        62 variables, 40 constraints (40 equalities), 60 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              exp division
Reference:    29.0473058164, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_4_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.91119600248, lb=0.8606, ub=0.9206))
    x.append(m.Var(662.233272702, lb=660.48, ub=666.48))
    x.append(m.Var(0.82598983024, lb=0.805, ub=0.865))
    x.append(m.Var(676.041264014, lb=673.04, ub=679.04))
    x.append(m.Var(0.83022400268, lb=0.7955, ub=0.8555))
    x.append(m.Var(682.594154898, lb=681.81, ub=687.81))
    x.append(m.Var(0.78157107184, lb=0.772, ub=0.832))
    x.append(m.Var(695.082138286, lb=692.47, ub=698.47))
    x.append(m.Var(0.74308648208, lb=0.722, ub=0.782))
    x.append(m.Var(704.2246819, lb=700.69, ub=706.69))
    x.append(m.Var(0.70314894428, lb=0.6893, ub=0.7493))
    x.append(m.Var(713.721950862, lb=711.9, ub=717.9))
    x.append(m.Var(0.68624309196, lb=0.6561, ub=0.7161))
    x.append(m.Var(724.68068727, lb=723.09, ub=729.09))
    x.append(m.Var(0.64443735532, lb=0.6088, ub=0.6688))
    x.append(m.Var(735.22278719, lb=732.44, ub=738.44))
    x.append(m.Var(0.57406172142, lb=0.567, ub=0.627))
    x.append(m.Var(744.731301632, lb=742.7, ub=748.7))
    x.append(m.Var(0.56674362762, lb=0.528, ub=0.588))
    x.append(m.Var(752.726835184, lb=750.94, ub=756.94))
    x.append(m.Var(0.02, lb=0.0001, ub=0.1))
    x.append(m.Var(12.5, lb=5, ub=15))
    x += [m.Var(0) for _ in range(10)]
    x.append(m.Var(0.96740482792, lb=0.9571, ub=1.0171))
    x.append(m.Var(0.11872252136, lb=0.0857, ub=0.1457))
    x.append(m.Var(546.276827424, lb=544.47, ub=550.47))
    x.append(m.Var(0.98374317202, lb=0.9703, ub=1.0303))
    x.append(m.Var(0.15937622082, lb=0.108, ub=0.168))
    x.append(m.Var(529.172682338, lb=528.77, ub=534.77))
    x.append(m.Var(1.03378705762, lb=0.9739, ub=1.0339))
    x.append(m.Var(0.21446798234, lb=0.155, ub=0.215))
    x.append(m.Var(513.783502802, lb=509.21, ub=515.21))
    x.append(m.Var(0.98438312554, lb=0.946, ub=1.006))
    x.append(m.Var(0.18550483198, lb=0.1705, ub=0.2305))
    x.append(m.Var(491.603571654, lb=487.59, ub=493.59))
    x.append(m.Var(1.00448201596, lb=0.9829, ub=1.0429))
    x.append(m.Var(0.2198894954, lb=0.212, ub=0.272))
    x.append(m.Var(462.570610728, lb=461.67, ub=467.67))
    x.append(m.Var(1.02815356872, lb=0.9783, ub=1.0383))
    x.append(m.Var(0.2838440676, lb=0.2439, ub=0.3039))
    x.append(m.Var(440.125145636, lb=435.47, ub=441.47))
    x.append(m.Var(0.98412953746, lb=0.9775, ub=1.0375))
    x.append(m.Var(0.30111036572, lb=0.2915, ub=0.3515))
    x.append(m.Var(410.274773866, lb=405.04, ub=411.04))
    x.append(m.Var(0.98654885932, lb=0.9694, ub=1.0294))
    x.append(m.Var(0.38746314426, lb=0.3441, ub=0.4041))
    x.append(m.Var(376.329492062, lb=372.56, ub=378.56))
    x.append(m.Var(0.99549841964, lb=0.9707, ub=1.0307))
    x.append(m.Var(0.38145273602, lb=0.3626, ub=0.4226))
    x.append(m.Var(337.539309084, lb=337.26, ub=343.26))
    x.append(m.Var(0.97822597558, lb=0.9673, ub=1.0273))
    x.append(m.Var(0.47394473282, lb=0.4403, ub=0.5003))
    x.append(m.Var(308.16977032, lb=303.55, ub=309.55))
    m.Equation(0.01*x[32] - 0.01*x[0] - x[22]*x[0] == 0)
    m.Equation(0.01*x[35] - 0.01*x[2] - x[23]*x[2] == 0)
    m.Equation(0.01*x[38] - 0.01*x[4] - x[24]*x[4] == 0)
    m.Equation(0.01*x[41] - 0.01*x[6] - x[25]*x[6] == 0)
    m.Equation(0.01*x[44] - 0.01*x[8] - x[26]*x[8] == 0)
    m.Equation(0.01*x[47] - 0.01*x[10] - x[27]*x[10] == 0)
    m.Equation(0.01*x[50] - 0.01*x[12] - x[28]*x[12] == 0)
    m.Equation(0.01*x[53] - 0.01*x[14] - x[29]*x[14] == 0)
    m.Equation(0.01*x[56] - 0.01*x[16] - x[30]*x[16] == 0)
    m.Equation(0.01*x[59] - 0.01*x[18] - x[31]*x[18] == 0)
    m.Equation(x[22]*x[0] - 0.01*x[33] == 0)
    m.Equation(x[23]*x[2] - 0.01*x[36] == 0)
    m.Equation(x[24]*x[4] - 0.01*x[39] == 0)
    m.Equation(x[25]*x[6] - 0.01*x[42] == 0)
    m.Equation(x[26]*x[8] - 0.01*x[45] == 0)
    m.Equation(x[27]*x[10] - 0.01*x[48] == 0)
    m.Equation(x[28]*x[12] - 0.01*x[51] == 0)
    m.Equation(x[29]*x[14] - 0.01*x[54] == 0)
    m.Equation(x[30]*x[16] - 0.01*x[57] == 0)
    m.Equation(x[31]*x[18] - 0.01*x[60] == 0)
    m.Equation(0.01*x[34] - 0.01*x[1] + 1000*(x[22]*x[0]) == 0)
    m.Equation(0.01*x[37] - 0.01*x[3] + 1000*(x[23]*x[2]) == 0)
    m.Equation(0.01*x[40] - 0.01*x[5] + 1000*(x[24]*x[4]) == 0)
    m.Equation(0.01*x[43] - 0.01*x[7] + 1000*(x[25]*x[6]) == 0)
    m.Equation(0.01*x[46] - 0.01*x[9] + 1000*(x[26]*x[8]) == 0)
    m.Equation(0.01*x[49] - 0.01*x[11] + 1000*(x[27]*x[10]) == 0)
    m.Equation(0.01*x[52] - 0.01*x[13] + 1000*(x[28]*x[12]) == 0)
    m.Equation(0.01*x[55] - 0.01*x[15] + 1000*(x[29]*x[14]) == 0)
    m.Equation(0.01*x[58] - 0.01*x[17] + 1000*(x[30]*x[16]) == 0)
    m.Equation(0.01*x[61] - 0.01*x[19] + 1000*(x[31]*x[18]) == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[1] - 1))) - x[22] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[3] - 1))) - x[23] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[5] - 1))) - x[24] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[7] - 1))) - x[25] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[9] - 1))) - x[26] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[11] - 1))) - x[27] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[13] - 1))) - x[28] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[15] - 1))) - x[29] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[17] - 1))) - x[30] == 0)
    m.Equation(x[20]*m.exp(-(x[21]*(800/x[19] - 1))) - x[31] == 0)
    m.Minimize((100*x[32] - 98.71)**2 + (100*x[0] - 89.06)**2 + (100*x[33] - 11.57)**2 + (x[34] - 547.47)**2
        + (x[1] - 663.48)**2 + (100*x[35] - 100.03)**2 + (100*x[2] - 83.5)**2 + (100*x[36] - 13.8)**2
        + (x[37] - 531.77)**2 + (x[3] - 676.04)**2 + (100*x[38] - 100.39)**2 + (100*x[4] - 82.55)**2
        + (100*x[39] - 18.5)**2 + (x[40] - 512.21)**2 + (x[5] - 684.81)**2 + (100*x[41] - 97.6)**2
        + (100*x[6] - 80.2)**2 + (100*x[42] - 20.05)**2 + (x[43] - 490.59)**2 + (x[7] - 695.47)**2
        + (100*x[44] - 101.29)**2 + (100*x[8] - 75.2)**2 + (100*x[45] - 24.2)**2 + (x[46] - 464.67)**2
        + (x[9] - 703.69)**2 + (100*x[47] - 100.83)**2 + (100*x[10] - 71.93)**2 + (100*x[48] - 27.39)**2
        + (x[49] - 438.47)**2 + (x[11] - 714.9)**2 + (100*x[50] - 100.75)**2 + (100*x[12] - 68.61)**2
        + (100*x[51] - 32.15)**2 + (x[52] - 408.04)**2 + (x[13] - 726.09)**2 + (100*x[53] - 99.94)**2
        + (100*x[14] - 63.88)**2 + (100*x[54] - 37.41)**2 + (x[55] - 375.56)**2 + (x[15] - 735.44)**2
        + (100*x[56] - 100.07)**2 + (100*x[16] - 59.7)**2 + (100*x[57] - 39.26)**2 + (x[58] - 340.26)**2
        + (x[17] - 745.7)**2 + (100*x[59] - 99.73)**2 + (100*x[18] - 55.8)**2 + (100*x[60] - 47.03)**2
        + (x[61] - 306.55)**2 + (x[19] - 753.94)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
