import gurobipy as gp
from gurobipy import GRB, quicksum
import numpy as np
def solve(data):
    PI = np.array([[1,0,0,0],
                  [0,1,0,0],
                  [0,1,0,0],
                  [0,0,1,0],
                  [0,0,0,1]])
    PB = np.array([[1,0,0,0],
                    [1,0,1,0],
                    [1,1,1,0],
                    [1,1,1,0],
                    [1,1,1,0],
                    [1,1,1,0],
                    [1,1,1,0],
                    [1,1,1,0],
                    [1,1,0,1],
                   [1,1,1,1]])
    IS = np.array([[1,1,0,0,0],
                    [0,0,1,0,0],
                    [0,0,0,1,1],
                    [0,0,0,0,0],
                    [0,0,0,0,0],
                    [0,0,0,0,0],
                    [0,0,0,0,0],
                    [0,0,0,0,0],
                    [0,0,0,0,0],
                   [0,0,0,0,0]])
    C = np.array([2,2,2,2,2])
    print(len(PB))
    n_teachers = 4
    n_blocks = 10
    n_sections = 5
    n_semesters = 10
    P = list(range(n_teachers))
    B = list(range(n_blocks))
    I = list(range(n_sections))
    S = list(range(n_semesters))
    md = gp.Model()
    X = md.addVars(I,B,P, vtype= GRB.BINARY, name = "X")
    md.setObjective(sum(X[i,b,p] for i in I for b in B for p in P), GRB.MINIMIZE)
    #Cada seccion debe tener al menos C_i bloques (cantidad de catedras)
    md.addConstrs(sum(X[i,b,p] for b in B for p in P) == C[i] for i in I )
    #Ningún curso se dicta en un mismo bloque
    md.addConstrs(quicksum(X[i,b,p] for p in P for i in I if IS[s,i]==1 )<= 1 for b in B for s in S)
    # # #Solo asignamos si el profe tiene disponible el bloque
    md.addConstrs((0 <= X[i, b, p] for i in I for b in B for p in P))
    md.addConstrs((X[i, b, p] <= PB[b, p] for i in I for b in B for p in P) )
    #Solo asignamos si el profe dicta el curso
    md.addConstrs((0 <= X[i, b, p] for i in I for b in B for p in P))
    md.addConstrs((X[i, b, p] <= PI[i, p] for i in I for b in B for p in P) )
    md.optimize()
    print("Solucion optima")
    for v in md.getVars():
        print('%s: %g' % (v.varName, v.x))
    print('Obj: %g' % md.objVal)

    for i in I:
        for b in B:
          for p in P:
            if X[i, b, p].x == 1:
                print(f"Curso {i} asignado al bloque {b}, lo dicta el profesor {p}: X[{i},{b}] = 1")