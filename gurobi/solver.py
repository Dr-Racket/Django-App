import gurobipy as gp
from gurobipy import GRB, quicksum
import numpy as np
def solve(data):
    print(data)
    teacher_blocks = {}
    catedras=2
    #print(data)
    parsed_dict = {}
    blocks_idx = {}
    count = 0
    teacher_index = 0
    for i in data:
        current_course =  i["name"]
        current_teacher = i ["teacher"]
        if current_teacher not in teacher_blocks:
            #Teacher has the same timeslots for every course!
            teacher_blocks[current_teacher] = {}
            blocks = []
            for bl in i["blocks"]:
                blocks.append(bl[1] * 6 + bl[0])
                blocks_idx[bl[1]*6+bl[0]] = [bl[0], bl[1]]
            teacher_blocks[current_teacher]["blocks"] = blocks
            teacher_blocks[current_teacher]["index"] = teacher_index
            teacher_index+=1
        #
        current_semester = int(i["global_semester"])
        #Las secciones son independientes del curso, dependen netamente del profesor.
        parsed_dict[current_course + " "+str(count)] = {}
        parsed_dict[current_course + " "+str(count)]["index"] = count
        parsed_dict[current_course + " "+str(count)]["teacher"] = current_teacher
        parsed_dict[current_course + " "+str(count)]["semester"] = current_semester
        count = count+1
    print(teacher_blocks)
    print(parsed_dict)
    SI = np.zeros([10,int(len(parsed_dict))])
    IP = np.zeros([len(parsed_dict), len(teacher_blocks)])
    for key,value in parsed_dict.items():
        #Primero, tenemos que asignar el semestre
        SI[value["semester"]-1, value["index"]] = 1
        teacher_idx = teacher_blocks[value["teacher"]]["index"]
        IP[value["index"], teacher_idx] = 1
    PB = np.zeros([30, len(teacher_blocks)])
    for key,value in teacher_blocks.items():
        idx = value["index"]
        for i in value["blocks"]:
            print(f"el profe {key} dicta en el horario {value}")
            PB[i, idx] = 1
    print(PB)
    print(SI)
    print(IP)
    P = list(range(len(teacher_blocks)))
    B = list(range(30))
    I = parsed_dict
    S = list(range(10))
    C = 2
    md = gp.Model()
    X = md.addVars(I,B, vtype= GRB.BINARY, name = "X")
    md.setObjective(sum(X[i,b] for i in I for b in B), GRB.MINIMIZE)
    #Cada seccion debe tener al menos C_i bloques (cantidad de catedras)
    md.addConstrs(sum(X[i,b] for b in B) == C for i in I )
    #Ningún curso se dicta en un mismo bloque
    md.addConstrs(quicksum(X[i,b] for i in I if SI[s,I[i]["index"]]==1 )<= 1 for b in B for s in S)
    #Ningún profe puede dar clases en un mismo bloque
    md.addConstrs(sum(X[i,b] for b in B) == C for i in I )
    # # #Solo asignamos si el profe tiene disponible el bloque
    md.addConstrs((0 <= X[i, b] for i in I for b in B))
    md.addConstrs((X[i, b] <= PB[b, teacher_blocks[parsed_dict[i]["teacher"]]["index"]] for i in I for b in B) )
    #Solo asignamos si el profe dicta el curso
    md.addConstrs((0 <= X[i, b] for i in I for b in B))
    md.addConstrs((X[i, b] <= IP[I[i]["index"], teacher_blocks[parsed_dict[i]["teacher"]]["index"]] for i in I for b in B) )
    for p in P:
        for b in B:
            var = gp.LinExpr()
            for i in I:
                if IP[I[i]["index"], p]:
                    print("pasamos")
                    var+=X[i,b]
            md.addConstr(var<=1)

    md.optimize()
    print("Solucion optima")
    results = []    
    for i in I:
        c_block = []
        for b in B:
            if X[i, b].x == 1:
                c_block.append(blocks_idx[b])
            

        #[0...29] => [[0,0], [1,0], ..., [5,4]] [hora, dia]
        print({'id':parsed_dict[i]['index'],
            'name': i,
            'teacher': parsed_dict[i]['teacher'],
            'blocks': c_block,  # Use c_block instead of B for the time slots
            'semesterincareer': parsed_dict[i]['semester']})
        results.append({
            'id':parsed_dict[i]['index'],
            'name': i,
            'teacher': parsed_dict[i]['teacher'],
            'blocks': c_block,  # Use c_block instead of B for the time slots
            'semesterincareer': parsed_dict[i]['semester']
        })
    return results
#dt =[{'id': 1, 'name': 'Ciencia e Ingeniería Computacional', 'teacher': 'Carol Moraga', 'blocks': [[0, 2], [0, 4], [1, 4], [2, 4]], 'global_semester': 8}, {'id': 2, 'name': 'Lenguajes de Programación', 'teacher': 'Carol Moraga', 'blocks': [[0, 2], [0, 4], [1, 2], [1, 4], [2, 3], [3, 3], [4, 4], [5, 4]], 'global_semester': 5}, {'id': 2, 'name': 'Lenguajes de Programación', 'teacher': 'Waldo Gálvez', 'blocks': [[0, 1], [1, 1], [2, 1], [3, 1], [4, 1], [5, 1]], 'global_semester': 5}]
#solve(dt)