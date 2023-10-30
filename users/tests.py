from django.test import TestCase
import os
# Get the parent directory of the current file
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
parent_dir = os.path.abspath(os.path.join(parent_dir, ".."))
parent_dir = parent_dir+"\\gurobi"

import sys
sys.path.append(parent_dir)
from optim import *
import numpy as np


# Create your tests here.

c = np.array([[10,3,4,6],[4,2,4,7],[2,2,2,2],[6,7,2,11]])
n = len(c)
I = range(n) # conjunto de maquinas
J = range(n) # conjunto de tareas

optim = gurobiOptim('name')
optim.setVars('BINARY', 'x', I, J)
x = optim.vars['x']

optim.setObjective(sum(c[i,j]*x[i,j] for i in I for j in J), 'MINIMIZE')

optim.setConstrs((sum(x[i,j] for i in I) == 1 for j in J), "Cada trabajo tiene una maquina")
optim.setConstr(x[0,1] == 0, _name="xD")
optim.OPTIMIZE()
optim.model.printAttr('x')