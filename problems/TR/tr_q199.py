# tr_q199
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  robot arm trajectory with joint limits
# Type:         QP, minimize
# Solver size:  60 variables (0 integer), 60 equations, 0 slacks
# Time points:  6
# Features:     dynamic optimization; differential equations; square system
# Reference:    5.0000000093, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 199
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
m.time = [0,1,2,3,4,5]
n_joints = 2
# Variables for joint angles
joints = m.Array(m.Var,n_joints,lb=0.0, ub=1.0)
# Decision variable
joint_velocity = m.Array(m.MV,n_joints,lb=0,ub=1.0)
# Dynamics of the robotic arm
for i in range(n_joints):
    m.Equation(joints[i].dt() == joint_velocity[i])
# Objective function (e.g., minimize velocity, achive endpoint)
[m.Minimize(0.001*joint_velocity[i]**2) for i in range(n_joints)]
[m.Minimize((joints[i]-i)**2) for i in range(n_joints)]
# Solve the trajectory optimization
m.options.IMODE=6
m.solve()
