"""hadamard

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  attempt to find Hadamard matrices of order N. The problem is to find an N by N orthonormal
              matrix Q, with column norms N, whose largest entry is as small as possible in
Type:         NLP, minimize
Solver size:  257 variables (0 integer), 256 equations, 192 slacks
Model:        65 variables, 256 constraints (64 equalities), 256 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; nonsmooth
Reference:    1.00000015042, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       hadamard.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(64)]
    x.append(m.Var(0, lb=0))
    d0 = m.Intermediate(x[0]*x[0] + x[8]*x[8] + x[16]*x[16] + x[24]*x[24] + x[32]*x[32] + x[40]*x[40] + x[48]*x[48]
        + x[56]*x[56])
    d1 = m.Intermediate(x[0]*x[1] + x[8]*x[9] + x[16]*x[17] + x[24]*x[25] + x[32]*x[33] + x[40]*x[41] + x[48]*x[49]
        + x[56]*x[57])
    d2 = m.Intermediate(x[0]*x[2] + x[8]*x[10] + x[16]*x[18] + x[24]*x[26] + x[32]*x[34] + x[40]*x[42] + x[48]*x[50]
        + x[56]*x[58])
    d3 = m.Intermediate(x[0]*x[3] + x[8]*x[11] + x[16]*x[19] + x[24]*x[27] + x[32]*x[35] + x[40]*x[43] + x[48]*x[51]
        + x[56]*x[59])
    d4 = m.Intermediate(x[0]*x[4] + x[8]*x[12] + x[16]*x[20] + x[24]*x[28] + x[32]*x[36] + x[40]*x[44] + x[48]*x[52]
        + x[56]*x[60])
    d5 = m.Intermediate(x[0]*x[5] + x[8]*x[13] + x[16]*x[21] + x[24]*x[29] + x[32]*x[37] + x[40]*x[45] + x[48]*x[53]
        + x[56]*x[61])
    d6 = m.Intermediate(x[0]*x[6] + x[8]*x[14] + x[16]*x[22] + x[24]*x[30] + x[32]*x[38] + x[40]*x[46] + x[48]*x[54]
        + x[56]*x[62])
    d7 = m.Intermediate(x[0]*x[7] + x[8]*x[15] + x[16]*x[23] + x[24]*x[31] + x[32]*x[39] + x[40]*x[47] + x[48]*x[55]
        + x[56]*x[63])
    d8 = m.Intermediate(x[1]*x[0] + x[9]*x[8] + x[17]*x[16] + x[25]*x[24] + x[33]*x[32] + x[41]*x[40] + x[49]*x[48]
        + x[57]*x[56])
    d9 = m.Intermediate(x[1]*x[1] + x[9]*x[9] + x[17]*x[17] + x[25]*x[25] + x[33]*x[33] + x[41]*x[41] + x[49]*x[49]
        + x[57]*x[57])
    d10 = m.Intermediate(x[1]*x[2] + x[9]*x[10] + x[17]*x[18] + x[25]*x[26] + x[33]*x[34] + x[41]*x[42] + x[49]*x[50]
        + x[57]*x[58])
    d11 = m.Intermediate(x[1]*x[3] + x[9]*x[11] + x[17]*x[19] + x[25]*x[27] + x[33]*x[35] + x[41]*x[43] + x[49]*x[51]
        + x[57]*x[59])
    d12 = m.Intermediate(x[1]*x[4] + x[9]*x[12] + x[17]*x[20] + x[25]*x[28] + x[33]*x[36] + x[41]*x[44] + x[49]*x[52]
        + x[57]*x[60])
    d13 = m.Intermediate(x[1]*x[5] + x[9]*x[13] + x[17]*x[21] + x[25]*x[29] + x[33]*x[37] + x[41]*x[45] + x[49]*x[53]
        + x[57]*x[61])
    d14 = m.Intermediate(x[1]*x[6] + x[9]*x[14] + x[17]*x[22] + x[25]*x[30] + x[33]*x[38] + x[41]*x[46] + x[49]*x[54]
        + x[57]*x[62])
    d15 = m.Intermediate(x[1]*x[7] + x[9]*x[15] + x[17]*x[23] + x[25]*x[31] + x[33]*x[39] + x[41]*x[47] + x[49]*x[55]
        + x[57]*x[63])
    d16 = m.Intermediate(x[2]*x[0] + x[10]*x[8] + x[18]*x[16] + x[26]*x[24] + x[34]*x[32] + x[42]*x[40] + x[50]*x[48]
        + x[58]*x[56])
    d17 = m.Intermediate(x[2]*x[1] + x[10]*x[9] + x[18]*x[17] + x[26]*x[25] + x[34]*x[33] + x[42]*x[41] + x[50]*x[49]
        + x[58]*x[57])
    d18 = m.Intermediate(x[2]*x[2] + x[10]*x[10] + x[18]*x[18] + x[26]*x[26] + x[34]*x[34] + x[42]*x[42] + x[50]*x[50]
        + x[58]*x[58])
    d19 = m.Intermediate(x[2]*x[3] + x[10]*x[11] + x[18]*x[19] + x[26]*x[27] + x[34]*x[35] + x[42]*x[43] + x[50]*x[51]
        + x[58]*x[59])
    d20 = m.Intermediate(x[2]*x[4] + x[10]*x[12] + x[18]*x[20] + x[26]*x[28] + x[34]*x[36] + x[42]*x[44] + x[50]*x[52]
        + x[58]*x[60])
    d21 = m.Intermediate(x[2]*x[5] + x[10]*x[13] + x[18]*x[21] + x[26]*x[29] + x[34]*x[37] + x[42]*x[45] + x[50]*x[53]
        + x[58]*x[61])
    d22 = m.Intermediate(x[2]*x[6] + x[10]*x[14] + x[18]*x[22] + x[26]*x[30] + x[34]*x[38] + x[42]*x[46] + x[50]*x[54]
        + x[58]*x[62])
    d23 = m.Intermediate(x[2]*x[7] + x[10]*x[15] + x[18]*x[23] + x[26]*x[31] + x[34]*x[39] + x[42]*x[47] + x[50]*x[55]
        + x[58]*x[63])
    d24 = m.Intermediate(x[3]*x[0] + x[11]*x[8] + x[19]*x[16] + x[27]*x[24] + x[35]*x[32] + x[43]*x[40] + x[51]*x[48]
        + x[59]*x[56])
    d25 = m.Intermediate(x[3]*x[1] + x[11]*x[9] + x[19]*x[17] + x[27]*x[25] + x[35]*x[33] + x[43]*x[41] + x[51]*x[49]
        + x[59]*x[57])
    d26 = m.Intermediate(x[3]*x[2] + x[11]*x[10] + x[19]*x[18] + x[27]*x[26] + x[35]*x[34] + x[43]*x[42] + x[51]*x[50]
        + x[59]*x[58])
    d27 = m.Intermediate(x[3]*x[3] + x[11]*x[11] + x[19]*x[19] + x[27]*x[27] + x[35]*x[35] + x[43]*x[43] + x[51]*x[51]
        + x[59]*x[59])
    d28 = m.Intermediate(x[3]*x[4] + x[11]*x[12] + x[19]*x[20] + x[27]*x[28] + x[35]*x[36] + x[43]*x[44] + x[51]*x[52]
        + x[59]*x[60])
    d29 = m.Intermediate(x[3]*x[5] + x[11]*x[13] + x[19]*x[21] + x[27]*x[29] + x[35]*x[37] + x[43]*x[45] + x[51]*x[53]
        + x[59]*x[61])
    d30 = m.Intermediate(x[3]*x[6] + x[11]*x[14] + x[19]*x[22] + x[27]*x[30] + x[35]*x[38] + x[43]*x[46] + x[51]*x[54]
        + x[59]*x[62])
    d31 = m.Intermediate(x[3]*x[7] + x[11]*x[15] + x[19]*x[23] + x[27]*x[31] + x[35]*x[39] + x[43]*x[47] + x[51]*x[55]
        + x[59]*x[63])
    d32 = m.Intermediate(x[4]*x[0] + x[12]*x[8] + x[20]*x[16] + x[28]*x[24] + x[36]*x[32] + x[44]*x[40] + x[52]*x[48]
        + x[60]*x[56])
    d33 = m.Intermediate(x[4]*x[1] + x[12]*x[9] + x[20]*x[17] + x[28]*x[25] + x[36]*x[33] + x[44]*x[41] + x[52]*x[49]
        + x[60]*x[57])
    d34 = m.Intermediate(x[4]*x[2] + x[12]*x[10] + x[20]*x[18] + x[28]*x[26] + x[36]*x[34] + x[44]*x[42] + x[52]*x[50]
        + x[60]*x[58])
    d35 = m.Intermediate(x[4]*x[3] + x[12]*x[11] + x[20]*x[19] + x[28]*x[27] + x[36]*x[35] + x[44]*x[43] + x[52]*x[51]
        + x[60]*x[59])
    d36 = m.Intermediate(x[4]*x[4] + x[12]*x[12] + x[20]*x[20] + x[28]*x[28] + x[36]*x[36] + x[44]*x[44] + x[52]*x[52]
        + x[60]*x[60])
    d37 = m.Intermediate(x[4]*x[5] + x[12]*x[13] + x[20]*x[21] + x[28]*x[29] + x[36]*x[37] + x[44]*x[45] + x[52]*x[53]
        + x[60]*x[61])
    d38 = m.Intermediate(x[4]*x[6] + x[12]*x[14] + x[20]*x[22] + x[28]*x[30] + x[36]*x[38] + x[44]*x[46] + x[52]*x[54]
        + x[60]*x[62])
    d39 = m.Intermediate(x[4]*x[7] + x[12]*x[15] + x[20]*x[23] + x[28]*x[31] + x[36]*x[39] + x[44]*x[47] + x[52]*x[55]
        + x[60]*x[63])
    d40 = m.Intermediate(x[5]*x[0] + x[13]*x[8] + x[21]*x[16] + x[29]*x[24] + x[37]*x[32] + x[45]*x[40] + x[53]*x[48]
        + x[61]*x[56])
    d41 = m.Intermediate(x[5]*x[1] + x[13]*x[9] + x[21]*x[17] + x[29]*x[25] + x[37]*x[33] + x[45]*x[41] + x[53]*x[49]
        + x[61]*x[57])
    d42 = m.Intermediate(x[5]*x[2] + x[13]*x[10] + x[21]*x[18] + x[29]*x[26] + x[37]*x[34] + x[45]*x[42] + x[53]*x[50]
        + x[61]*x[58])
    d43 = m.Intermediate(x[5]*x[3] + x[13]*x[11] + x[21]*x[19] + x[29]*x[27] + x[37]*x[35] + x[45]*x[43] + x[53]*x[51]
        + x[61]*x[59])
    d44 = m.Intermediate(x[5]*x[4] + x[13]*x[12] + x[21]*x[20] + x[29]*x[28] + x[37]*x[36] + x[45]*x[44] + x[53]*x[52]
        + x[61]*x[60])
    d45 = m.Intermediate(x[5]*x[5] + x[13]*x[13] + x[21]*x[21] + x[29]*x[29] + x[37]*x[37] + x[45]*x[45] + x[53]*x[53]
        + x[61]*x[61])
    d46 = m.Intermediate(x[5]*x[6] + x[13]*x[14] + x[21]*x[22] + x[29]*x[30] + x[37]*x[38] + x[45]*x[46] + x[53]*x[54]
        + x[61]*x[62])
    d47 = m.Intermediate(x[5]*x[7] + x[13]*x[15] + x[21]*x[23] + x[29]*x[31] + x[37]*x[39] + x[45]*x[47] + x[53]*x[55]
        + x[61]*x[63])
    d48 = m.Intermediate(x[6]*x[0] + x[14]*x[8] + x[22]*x[16] + x[30]*x[24] + x[38]*x[32] + x[46]*x[40] + x[54]*x[48]
        + x[62]*x[56])
    d49 = m.Intermediate(x[6]*x[1] + x[14]*x[9] + x[22]*x[17] + x[30]*x[25] + x[38]*x[33] + x[46]*x[41] + x[54]*x[49]
        + x[62]*x[57])
    d50 = m.Intermediate(x[6]*x[2] + x[14]*x[10] + x[22]*x[18] + x[30]*x[26] + x[38]*x[34] + x[46]*x[42] + x[54]*x[50]
        + x[62]*x[58])
    d51 = m.Intermediate(x[6]*x[3] + x[14]*x[11] + x[22]*x[19] + x[30]*x[27] + x[38]*x[35] + x[46]*x[43] + x[54]*x[51]
        + x[62]*x[59])
    d52 = m.Intermediate(x[6]*x[4] + x[14]*x[12] + x[22]*x[20] + x[30]*x[28] + x[38]*x[36] + x[46]*x[44] + x[54]*x[52]
        + x[62]*x[60])
    d53 = m.Intermediate(x[6]*x[5] + x[14]*x[13] + x[22]*x[21] + x[30]*x[29] + x[38]*x[37] + x[46]*x[45] + x[54]*x[53]
        + x[62]*x[61])
    d54 = m.Intermediate(x[6]*x[6] + x[14]*x[14] + x[22]*x[22] + x[30]*x[30] + x[38]*x[38] + x[46]*x[46] + x[54]*x[54]
        + x[62]*x[62])
    d55 = m.Intermediate(x[6]*x[7] + x[14]*x[15] + x[22]*x[23] + x[30]*x[31] + x[38]*x[39] + x[46]*x[47] + x[54]*x[55]
        + x[62]*x[63])
    d56 = m.Intermediate(x[7]*x[0] + x[15]*x[8] + x[23]*x[16] + x[31]*x[24] + x[39]*x[32] + x[47]*x[40] + x[55]*x[48]
        + x[63]*x[56])
    d57 = m.Intermediate(x[7]*x[1] + x[15]*x[9] + x[23]*x[17] + x[31]*x[25] + x[39]*x[33] + x[47]*x[41] + x[55]*x[49]
        + x[63]*x[57])
    d58 = m.Intermediate(x[7]*x[2] + x[15]*x[10] + x[23]*x[18] + x[31]*x[26] + x[39]*x[34] + x[47]*x[42] + x[55]*x[50]
        + x[63]*x[58])
    d59 = m.Intermediate(x[7]*x[3] + x[15]*x[11] + x[23]*x[19] + x[31]*x[27] + x[39]*x[35] + x[47]*x[43] + x[55]*x[51]
        + x[63]*x[59])
    d60 = m.Intermediate(x[7]*x[4] + x[15]*x[12] + x[23]*x[20] + x[31]*x[28] + x[39]*x[36] + x[47]*x[44] + x[55]*x[52]
        + x[63]*x[60])
    d61 = m.Intermediate(x[7]*x[5] + x[15]*x[13] + x[23]*x[21] + x[31]*x[29] + x[39]*x[37] + x[47]*x[45] + x[55]*x[53]
        + x[63]*x[61])
    d62 = m.Intermediate(x[7]*x[6] + x[15]*x[14] + x[23]*x[22] + x[31]*x[30] + x[39]*x[38] + x[47]*x[46] + x[55]*x[54]
        + x[63]*x[62])
    d63 = m.Intermediate(x[7]*x[7] + x[15]*x[15] + x[23]*x[23] + x[31]*x[31] + x[39]*x[39] + x[47]*x[47] + x[55]*x[55]
        + x[63]*x[63])
    m.Equation(d0 == 8)
    m.Equation(d1 == 8)
    m.Equation(d2 == 8)
    m.Equation(d3 == 8)
    m.Equation(d4 == 8)
    m.Equation(d5 == 8)
    m.Equation(d6 == 8)
    m.Equation(d7 == 8)
    m.Equation(d8 == 8)
    m.Equation(d9 == 8)
    m.Equation(d10 == 8)
    m.Equation(d11 == 8)
    m.Equation(d12 == 8)
    m.Equation(d13 == 8)
    m.Equation(d14 == 8)
    m.Equation(d15 == 8)
    m.Equation(d16 == 8)
    m.Equation(d17 == 8)
    m.Equation(d18 == 8)
    m.Equation(d19 == 8)
    m.Equation(d20 == 8)
    m.Equation(d21 == 8)
    m.Equation(d22 == 8)
    m.Equation(d23 == 8)
    m.Equation(d24 == 8)
    m.Equation(d25 == 8)
    m.Equation(d26 == 8)
    m.Equation(d27 == 8)
    m.Equation(d28 == 8)
    m.Equation(d29 == 8)
    m.Equation(d30 == 8)
    m.Equation(d31 == 8)
    m.Equation(d32 == 8)
    m.Equation(d33 == 8)
    m.Equation(d34 == 8)
    m.Equation(d35 == 8)
    m.Equation(d36 == 8)
    m.Equation(d37 == 8)
    m.Equation(d38 == 8)
    m.Equation(d39 == 8)
    m.Equation(d40 == 8)
    m.Equation(d41 == 8)
    m.Equation(d42 == 8)
    m.Equation(d43 == 8)
    m.Equation(d44 == 8)
    m.Equation(d45 == 8)
    m.Equation(d46 == 8)
    m.Equation(d47 == 8)
    m.Equation(d48 == 8)
    m.Equation(d49 == 8)
    m.Equation(d50 == 8)
    m.Equation(d51 == 8)
    m.Equation(d52 == 8)
    m.Equation(d53 == 8)
    m.Equation(d54 == 8)
    m.Equation(d55 == 8)
    m.Equation(d56 == 8)
    m.Equation(d57 == 8)
    m.Equation(d58 == 8)
    m.Equation(d59 == 8)
    m.Equation(d60 == 8)
    m.Equation(d61 == 8)
    m.Equation(d62 == 8)
    m.Equation(d63 == 8)
    m.Equation(m.abs(x[0]) <= 1)
    m.Equation(m.abs(x[1]) <= 1)
    m.Equation(m.abs(x[2]) <= 1)
    m.Equation(m.abs(x[3]) <= 1)
    m.Equation(m.abs(x[4]) <= 1)
    m.Equation(m.abs(x[5]) <= 1)
    m.Equation(m.abs(x[6]) <= 1)
    m.Equation(m.abs(x[7]) <= 1)
    m.Equation(m.abs(x[8]) <= 1)
    m.Equation(m.abs(x[9]) <= 1)
    m.Equation(m.abs(x[10]) <= 1)
    m.Equation(m.abs(x[11]) <= 1)
    m.Equation(m.abs(x[12]) <= 1)
    m.Equation(m.abs(x[13]) <= 1)
    m.Equation(m.abs(x[14]) <= 1)
    m.Equation(m.abs(x[15]) <= 1)
    m.Equation(m.abs(x[16]) <= 1)
    m.Equation(m.abs(x[17]) <= 1)
    m.Equation(m.abs(x[18]) <= 1)
    m.Equation(m.abs(x[19]) <= 1)
    m.Equation(m.abs(x[20]) <= 1)
    m.Equation(m.abs(x[21]) <= 1)
    m.Equation(m.abs(x[22]) <= 1)
    m.Equation(m.abs(x[23]) <= 1)
    m.Equation(m.abs(x[24]) <= 1)
    m.Equation(m.abs(x[25]) <= 1)
    m.Equation(m.abs(x[26]) <= 1)
    m.Equation(m.abs(x[27]) <= 1)
    m.Equation(m.abs(x[28]) <= 1)
    m.Equation(m.abs(x[29]) <= 1)
    m.Equation(m.abs(x[30]) <= 1)
    m.Equation(m.abs(x[31]) <= 1)
    m.Equation(m.abs(x[32]) <= 1)
    m.Equation(m.abs(x[33]) <= 1)
    m.Equation(m.abs(x[34]) <= 1)
    m.Equation(m.abs(x[35]) <= 1)
    m.Equation(m.abs(x[36]) <= 1)
    m.Equation(m.abs(x[37]) <= 1)
    m.Equation(m.abs(x[38]) <= 1)
    m.Equation(m.abs(x[39]) <= 1)
    m.Equation(m.abs(x[40]) <= 1)
    m.Equation(m.abs(x[41]) <= 1)
    m.Equation(m.abs(x[42]) <= 1)
    m.Equation(m.abs(x[43]) <= 1)
    m.Equation(m.abs(x[44]) <= 1)
    m.Equation(m.abs(x[45]) <= 1)
    m.Equation(m.abs(x[46]) <= 1)
    m.Equation(m.abs(x[47]) <= 1)
    m.Equation(m.abs(x[48]) <= 1)
    m.Equation(m.abs(x[49]) <= 1)
    m.Equation(m.abs(x[50]) <= 1)
    m.Equation(m.abs(x[51]) <= 1)
    m.Equation(m.abs(x[52]) <= 1)
    m.Equation(m.abs(x[53]) <= 1)
    m.Equation(m.abs(x[54]) <= 1)
    m.Equation(m.abs(x[55]) <= 1)
    m.Equation(m.abs(x[56]) <= 1)
    m.Equation(m.abs(x[57]) <= 1)
    m.Equation(m.abs(x[58]) <= 1)
    m.Equation(m.abs(x[59]) <= 1)
    m.Equation(m.abs(x[60]) <= 1)
    m.Equation(m.abs(x[61]) <= 1)
    m.Equation(m.abs(x[62]) <= 1)
    m.Equation(m.abs(x[63]) <= 1)
    m.Equation(x[64] - x[0] >= 0)
    m.Equation(x[64] - x[1] >= 0)
    m.Equation(x[64] - x[2] >= 0)
    m.Equation(x[64] - x[3] >= 0)
    m.Equation(x[64] - x[4] >= 0)
    m.Equation(x[64] - x[5] >= 0)
    m.Equation(x[64] - x[6] >= 0)
    m.Equation(x[64] - x[7] >= 0)
    m.Equation(x[64] - x[8] >= 0)
    m.Equation(x[64] - x[9] >= 0)
    m.Equation(x[64] - x[10] >= 0)
    m.Equation(x[64] - x[11] >= 0)
    m.Equation(x[64] - x[12] >= 0)
    m.Equation(x[64] - x[13] >= 0)
    m.Equation(x[64] - x[14] >= 0)
    m.Equation(x[64] - x[15] >= 0)
    m.Equation(x[64] - x[16] >= 0)
    m.Equation(x[64] - x[17] >= 0)
    m.Equation(x[64] - x[18] >= 0)
    m.Equation(x[64] - x[19] >= 0)
    m.Equation(x[64] - x[20] >= 0)
    m.Equation(x[64] - x[21] >= 0)
    m.Equation(x[64] - x[22] >= 0)
    m.Equation(x[64] - x[23] >= 0)
    m.Equation(x[64] - x[24] >= 0)
    m.Equation(x[64] - x[25] >= 0)
    m.Equation(x[64] - x[26] >= 0)
    m.Equation(x[64] - x[27] >= 0)
    m.Equation(x[64] - x[28] >= 0)
    m.Equation(x[64] - x[29] >= 0)
    m.Equation(x[64] - x[30] >= 0)
    m.Equation(x[64] - x[31] >= 0)
    m.Equation(x[64] - x[32] >= 0)
    m.Equation(x[64] - x[33] >= 0)
    m.Equation(x[64] - x[34] >= 0)
    m.Equation(x[64] - x[35] >= 0)
    m.Equation(x[64] - x[36] >= 0)
    m.Equation(x[64] - x[37] >= 0)
    m.Equation(x[64] - x[38] >= 0)
    m.Equation(x[64] - x[39] >= 0)
    m.Equation(x[64] - x[40] >= 0)
    m.Equation(x[64] - x[41] >= 0)
    m.Equation(x[64] - x[42] >= 0)
    m.Equation(x[64] - x[43] >= 0)
    m.Equation(x[64] - x[44] >= 0)
    m.Equation(x[64] - x[45] >= 0)
    m.Equation(x[64] - x[46] >= 0)
    m.Equation(x[64] - x[47] >= 0)
    m.Equation(x[64] - x[48] >= 0)
    m.Equation(x[64] - x[49] >= 0)
    m.Equation(x[64] - x[50] >= 0)
    m.Equation(x[64] - x[51] >= 0)
    m.Equation(x[64] - x[52] >= 0)
    m.Equation(x[64] - x[53] >= 0)
    m.Equation(x[64] - x[54] >= 0)
    m.Equation(x[64] - x[55] >= 0)
    m.Equation(x[64] - x[56] >= 0)
    m.Equation(x[64] - x[57] >= 0)
    m.Equation(x[64] - x[58] >= 0)
    m.Equation(x[64] - x[59] >= 0)
    m.Equation(x[64] - x[60] >= 0)
    m.Equation(x[64] - x[61] >= 0)
    m.Equation(x[64] - x[62] >= 0)
    m.Equation(x[64] - x[63] >= 0)
    m.Equation(x[0] + x[64] >= 0)
    m.Equation(x[1] + x[64] >= 0)
    m.Equation(x[2] + x[64] >= 0)
    m.Equation(x[3] + x[64] >= 0)
    m.Equation(x[4] + x[64] >= 0)
    m.Equation(x[5] + x[64] >= 0)
    m.Equation(x[6] + x[64] >= 0)
    m.Equation(x[7] + x[64] >= 0)
    m.Equation(x[8] + x[64] >= 0)
    m.Equation(x[9] + x[64] >= 0)
    m.Equation(x[10] + x[64] >= 0)
    m.Equation(x[11] + x[64] >= 0)
    m.Equation(x[12] + x[64] >= 0)
    m.Equation(x[13] + x[64] >= 0)
    m.Equation(x[14] + x[64] >= 0)
    m.Equation(x[15] + x[64] >= 0)
    m.Equation(x[16] + x[64] >= 0)
    m.Equation(x[17] + x[64] >= 0)
    m.Equation(x[18] + x[64] >= 0)
    m.Equation(x[19] + x[64] >= 0)
    m.Equation(x[20] + x[64] >= 0)
    m.Equation(x[21] + x[64] >= 0)
    m.Equation(x[22] + x[64] >= 0)
    m.Equation(x[23] + x[64] >= 0)
    m.Equation(x[24] + x[64] >= 0)
    m.Equation(x[25] + x[64] >= 0)
    m.Equation(x[26] + x[64] >= 0)
    m.Equation(x[27] + x[64] >= 0)
    m.Equation(x[28] + x[64] >= 0)
    m.Equation(x[29] + x[64] >= 0)
    m.Equation(x[30] + x[64] >= 0)
    m.Equation(x[31] + x[64] >= 0)
    m.Equation(x[32] + x[64] >= 0)
    m.Equation(x[33] + x[64] >= 0)
    m.Equation(x[34] + x[64] >= 0)
    m.Equation(x[35] + x[64] >= 0)
    m.Equation(x[36] + x[64] >= 0)
    m.Equation(x[37] + x[64] >= 0)
    m.Equation(x[38] + x[64] >= 0)
    m.Equation(x[39] + x[64] >= 0)
    m.Equation(x[40] + x[64] >= 0)
    m.Equation(x[41] + x[64] >= 0)
    m.Equation(x[42] + x[64] >= 0)
    m.Equation(x[43] + x[64] >= 0)
    m.Equation(x[44] + x[64] >= 0)
    m.Equation(x[45] + x[64] >= 0)
    m.Equation(x[46] + x[64] >= 0)
    m.Equation(x[47] + x[64] >= 0)
    m.Equation(x[48] + x[64] >= 0)
    m.Equation(x[49] + x[64] >= 0)
    m.Equation(x[50] + x[64] >= 0)
    m.Equation(x[51] + x[64] >= 0)
    m.Equation(x[52] + x[64] >= 0)
    m.Equation(x[53] + x[64] >= 0)
    m.Equation(x[54] + x[64] >= 0)
    m.Equation(x[55] + x[64] >= 0)
    m.Equation(x[56] + x[64] >= 0)
    m.Equation(x[57] + x[64] >= 0)
    m.Equation(x[58] + x[64] >= 0)
    m.Equation(x[59] + x[64] >= 0)
    m.Equation(x[60] + x[64] >= 0)
    m.Equation(x[61] + x[64] >= 0)
    m.Equation(x[62] + x[64] >= 0)
    m.Equation(x[63] + x[64] >= 0)
    m.Minimize(m.abs(x[64]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
