"""swopf

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  optimal electrical powerflow system design problem from Switzerland
Type:         NLP, minimize
Solver size:  97 variables (0 integer), 92 equations, 14 slacks
Model:        83 variables, 92 constraints (78 equalities), 224 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.0678601830654, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       swopf.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [1, 0, 1.001, 0, 1.05, 0, 1.001, 0, 1.05, 0, 1.001, 0, 1.001, 0, -0.005, 0.066, 0.005, -0.066, -0.005, 
        -0.066, 0.005, 0.066, 0, 0.136, 0, 0.136, 0, -0.136, 0, -0.136, 0, 0.091, 0, 0.091, 0, -0.091, 0, -0.091, 
        0.338, -4.055, -0.338, 4.055, 0.355, 4.258, -0.338, -4.059, 0, 0.136, 0, 0.136, 0, -0.136, 0, -0.136, 
        0.169, -2.028, -0.169, 2.028, 0.177, 2.129, -0.169, -2.03, 0, 0.091, 0, 0.091, 0, -0.091, 0, -0.091, 
        1, 1.002, 1.102, 1.002, 1.102, 1.002, 1.002, 3, 5, 2, 0, 0, 0]
    lb = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, 0.81, 0.81, 0.941, 0.941, 0.941, 0.941, 0.941, 0.5, 0.5, 0.2, None, None, None]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, 1.21, 1.21, 1.21, 1.21, 1.21, 1.21, 1.21, 10, 10, 4, None, None, None]
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(83)]
    m.Equation(x[70] - x[1]*x[1] - x[0]*x[0] == 0)
    m.Equation(x[71] - x[3]*x[3] - x[2]*x[2] == 0)
    m.Equation(x[72] - x[5]*x[5] - x[4]*x[4] == 0)
    m.Equation(x[73] - x[7]*x[7] - x[6]*x[6] == 0)
    m.Equation(x[74] - x[9]*x[9] - x[8]*x[8] == 0)
    m.Equation(x[75] - x[11]*x[11] - x[10]*x[10] == 0)
    m.Equation(x[76] - x[13]*x[13] - x[12]*x[12] == 0)
    m.Equation(x[18] - x[15]*x[1] - x[14]*x[0] == 0)
    m.Equation(x[19] + x[15]*x[0] - x[14]*x[1] == 0)
    m.Equation(x[20] - x[17]*x[3] - x[16]*x[2] == 0)
    m.Equation(x[21] + x[17]*x[2] - x[16]*x[3] == 0)
    m.Equation(-(x[19]*x[19]) - x[18]*x[18] >= -16)
    m.Equation(-(x[21]*x[21]) - x[20]*x[20] >= -16)
    m.Equation(x[26] - x[23]*x[3] - x[22]*x[2] == 0)
    m.Equation(x[27] + x[23]*x[2] - x[22]*x[3] == 0)
    m.Equation(x[28] - x[25]*x[11] - x[24]*x[10] == 0)
    m.Equation(x[29] + x[25]*x[10] - x[24]*x[11] == 0)
    m.Equation(-(x[27]*x[27]) - x[26]*x[26] >= -4)
    m.Equation(-(x[29]*x[29]) - x[28]*x[28] >= -4)
    m.Equation(x[34] - x[31]*x[3] - x[30]*x[2] == 0)
    m.Equation(x[35] + x[31]*x[2] - x[30]*x[3] == 0)
    m.Equation(x[36] - x[33]*x[7] - x[32]*x[6] == 0)
    m.Equation(x[37] + x[33]*x[6] - x[32]*x[7] == 0)
    m.Equation(-(x[35]*x[35]) - x[34]*x[34] >= -4)
    m.Equation(-(x[37]*x[37]) - x[36]*x[36] >= -4)
    m.Equation(x[42] - x[39]*x[5] - x[38]*x[4] == 0)
    m.Equation(x[43] + x[39]*x[4] - x[38]*x[5] == 0)
    m.Equation(x[44] - x[41]*x[7] - x[40]*x[6] == 0)
    m.Equation(x[45] + x[41]*x[6] - x[40]*x[7] == 0)
    m.Equation(-(x[43]*x[43]) - x[42]*x[42] >= -25)
    m.Equation(-(x[45]*x[45]) - x[44]*x[44] >= -25)
    m.Equation(x[50] - x[47]*x[7] - x[46]*x[6] == 0)
    m.Equation(x[51] + x[47]*x[6] - x[46]*x[7] == 0)
    m.Equation(x[52] - x[49]*x[13] - x[48]*x[12] == 0)
    m.Equation(x[53] + x[49]*x[12] - x[48]*x[13] == 0)
    m.Equation(-(x[51]*x[51]) - x[50]*x[50] >= -4)
    m.Equation(-(x[53]*x[53]) - x[52]*x[52] >= -4)
    m.Equation(x[58] - x[55]*x[9] - x[54]*x[8] == 0)
    m.Equation(x[59] + x[55]*x[8] - x[54]*x[9] == 0)
    m.Equation(x[60] - x[57]*x[11] - x[56]*x[10] == 0)
    m.Equation(x[61] + x[57]*x[10] - x[56]*x[11] == 0)
    m.Equation(-(x[59]*x[59]) - x[58]*x[58] >= -6.25)
    m.Equation(-(x[61]*x[61]) - x[60]*x[60] >= -6.25)
    m.Equation(x[66] - x[63]*x[11] - x[62]*x[10] == 0)
    m.Equation(x[67] + x[63]*x[10] - x[62]*x[11] == 0)
    m.Equation(x[68] - x[65]*x[13] - x[64]*x[12] == 0)
    m.Equation(x[69] + x[65]*x[12] - x[64]*x[13] == 0)
    m.Equation(-(x[67]*x[67]) - x[66]*x[66] >= -4)
    m.Equation(-(x[69]*x[69]) - x[68]*x[68] >= -4)
    m.Equation(x[1] == 0)
    m.Equation(5.299*x[2] - 5.299*x[0] - 66.243*x[1] + 66.243*x[3] + x[14] == 0)
    m.Equation(66.243*x[0] - 5.299*x[1] - 66.243*x[2] + 5.299*x[3] + x[15] == 0)
    m.Equation(5.299*x[0] + 66.243*x[1] - 5.299*x[2] - 66.243*x[3] + x[16] == 0)
    m.Equation(5.299*x[1] - 66.243*x[0] + 66.243*x[2] - 5.299*x[3] + x[17] == 0)
    m.Equation(x[77] - x[18] == 0)
    m.Equation(-x[20] - x[26] - x[34] == 2)
    m.Equation(x[80] - x[19] == 0)
    m.Equation(-x[21] - x[27] - x[35] == 3)
    m.Equation(1.175*x[10] - 1.175*x[2] - 6.915*x[3] + 7.051*x[11] + x[22] == 0)
    m.Equation(6.915*x[2] - 1.175*x[3] - 7.051*x[10] + 1.175*x[11] + x[23] == 0)
    m.Equation(1.175*x[2] + 7.051*x[3] - 1.175*x[10] - 6.915*x[11] + x[24] == 0)
    m.Equation(1.175*x[3] - 7.051*x[2] + 6.915*x[10] - 1.175*x[11] + x[25] == 0)
    m.Equation(-x[28] - x[60] - x[66] == 1)
    m.Equation(-x[29] - x[61] - x[67] == 0.3)
    m.Equation(1.726*x[6] - 1.726*x[2] - 10.498*x[3] + 10.588*x[7] + x[30] == 0)
    m.Equation(10.498*x[2] - 1.726*x[3] - 10.588*x[6] + 1.726*x[7] + x[31] == 0)
    m.Equation(1.726*x[2] + 10.588*x[3] - 1.726*x[6] - 10.498*x[7] + x[32] == 0)
    m.Equation(1.726*x[3] - 10.588*x[2] + 10.498*x[6] - 1.726*x[7] + x[33] == 0)
    m.Equation(-x[36] - x[44] - x[50] == 2)
    m.Equation(-x[37] - x[45] - x[51] == 0.2)
    m.Equation(6.897*x[6] - 6.897*x[4] - 82.759*x[5] + 82.759*x[7] + x[38] == 0)
    m.Equation(82.759*x[4] - 6.897*x[5] - 82.759*x[6] + 6.897*x[7] + x[39] == 0)
    m.Equation(6.897*x[4] + 82.759*x[5] - 6.897*x[6] - 82.759*x[7] + x[40] == 0)
    m.Equation(6.897*x[5] - 82.759*x[4] + 82.759*x[6] - 6.897*x[7] + x[41] == 0)
    m.Equation(x[78] - x[42] == 0.6)
    m.Equation(x[81] - x[43] == 0.08)
    m.Equation(1.175*x[12] - 1.175*x[6] - 6.915*x[7] + 7.051*x[13] + x[46] == 0)
    m.Equation(6.915*x[6] - 1.175*x[7] - 7.051*x[12] + 1.175*x[13] + x[47] == 0)
    m.Equation(1.175*x[6] + 7.051*x[7] - 1.175*x[12] - 6.915*x[13] + x[48] == 0)
    m.Equation(1.175*x[7] - 7.051*x[6] + 6.915*x[12] - 1.175*x[13] + x[49] == 0)
    m.Equation(-x[52] - x[68] == 2)
    m.Equation(-x[53] - x[69] == 1)
    m.Equation(3.448*x[10] - 3.448*x[8] - 41.379*x[9] + 41.379*x[11] + x[54] == 0)
    m.Equation(41.379*x[8] - 3.448*x[9] - 41.379*x[10] + 3.448*x[11] + x[55] == 0)
    m.Equation(3.448*x[8] + 41.379*x[9] - 3.448*x[10] - 41.379*x[11] + x[56] == 0)
    m.Equation(3.448*x[9] - 41.379*x[8] + 41.379*x[10] - 3.448*x[11] + x[57] == 0)
    m.Equation(x[79] - x[58] == 0.5)
    m.Equation(x[82] - x[59] == 0.05)
    m.Equation(1.726*x[12] - 1.726*x[10] - 10.498*x[11] + 10.588*x[13] + x[62] == 0)
    m.Equation(10.498*x[10] - 1.726*x[11] - 10.588*x[12] + 1.726*x[13] + x[63] == 0)
    m.Equation(1.726*x[10] + 10.588*x[11] - 1.726*x[12] - 10.498*x[13] + x[64] == 0)
    m.Equation(1.726*x[11] - 10.588*x[10] + 10.498*x[12] - 1.726*x[13] + x[65] == 0)
    m.Minimize(x[18] + x[20] + x[26] + x[28] + x[34] + x[36] + x[42] + x[44] + x[50] + x[52] + x[58] + x[60] + x[66]
        + x[68])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
