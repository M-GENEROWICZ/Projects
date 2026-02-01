from Ullman import *

def graphs_equal(A, B):
    return A.matrix == B.matrix

def copy_matrix(M):
    copy = adjaciency_matrix_graph()
    for v in M.vertices_list:
        copy.insert_vertex(vertex(v.key))  
    copy.matrix = [row[:] for row in M.matrix]
    return copy

def getM0(P: adjaciency_matrix_graph, G: adjaciency_matrix_graph) -> list[list[int]]:
    nP = len(P.vertices_list)
    nG = len(G.vertices_list)

    M0 = [[0 for _ in range(nG)] for _ in range(nP)]

    for i in range(nP):
        deg_P = len(P.neighbors(i))  # stopień wierzchołka z grafu P
        for j in range(nG):
            deg_G = len(G.neighbors(j))  # stopień wierzchołka z grafu G
            if deg_P <= deg_G:
                M0[i][j] = 1
    return M0


def Ullman(use, row, M, graf_G, graf_P, wywolan, izomorfizm=[]):
    wywolan += 1
    if row == len(graf_P.vertices_list):
        Q = M * graf_G
        QT = Q.transpose()
        Q_final = M * QT
        if graphs_equal(Q_final, graf_P):
            izomorfizm.append(copy_matrix(M))
        return wywolan

    for col in range(len(graf_G.vertices_list)):
        if use[col] == 0:
            use[col] = 1
            for i in range(len(graf_G.vertices_list)):
                M.matrix[row][i] = 0
            M.matrix[row][col] = 1
            wywolan = Ullman(use, row + 1, M, graf_G, graf_P, wywolan, izomorfizm)
            use[col] = 0
    return wywolan


def Ullman2(use, row, M, graf_G, graf_P, wywolan, izomorfizm=[]):
    wywolan += 1
    if row == len(graf_P.vertices_list):
        Q = M * graf_G
        QT = Q.transpose()
        Q_final = M * QT
        if graphs_equal(Q_final, graf_P):
            izomorfizm.append(copy_matrix(M))
        return wywolan

    M_copy = copy_matrix(M)
    for col in range(len(graf_G.vertices_list)):
        if use[col] == 0 and M.matrix[row][col] != 0:
            use[col] = 1
            M_copy.matrix[row] = [0] * len(graf_G.vertices_list)
            M_copy.matrix[row][col] = 1
            wywolan = Ullman2(use, row + 1, M_copy, graf_G, graf_P, wywolan, izomorfizm)
            use[col] = 0
    return wywolan


def prune(M: adjaciency_matrix_graph, P: adjaciency_matrix_graph, G: adjaciency_matrix_graph):
    changed = True
    while changed:
        changed = False
        for i in range(len(M.matrix)):
            for j in range(len(M.matrix[i])):
                if M.matrix[i][j] == 1:
                    neighbors_P = P.neighbors(i)
                    neighbors_G = G.neighbors(j)
                    for x, _ in neighbors_P:
                        # jeśli żaden z sąsiadów j w G nie ma takiego stopnia jak x w P – eliminujemy
                        if len(P.neighbors(x)) not in [len(G.neighbors(y)) for y, _ in neighbors_G]:
                            M.matrix[i][j] = 0
                            changed = True
                            break
    return M


def Ullman3(used, curr_row, M, G, P, wywolanie, izomorfizm):
    if curr_row == len(P.vertices_list):
        Q = M * G
        QT = Q.transpose()
        Q_final = M * QT
        if graphs_equal(Q_final, P):
            izomorfizm.append(copy_matrix(M))
        return wywolanie + 1

    M_copy = copy_matrix(M)
    M_copy = prune(M_copy, P, G)

    for c in range(len(M.matrix[0])):
        if not used[c] and M.matrix[curr_row][c] != 0:
            used[c] = True
            M_copy.matrix[curr_row] = [0] * len(M.matrix[0])
            M_copy.matrix[curr_row][c] = 1
            wywolanie = Ullman2(used, curr_row + 1, M_copy, G, P, wywolanie, izomorfizm)
            used[c] = False
    return wywolanie + 1


graph_G = [('A', 'B', 1), ('B', 'F', 1), ('B', 'C', 1),
           ('C', 'D', 1), ('C', 'E', 1), ('D', 'E', 1)]
graph_P = [('A', 'B', 1), ('B', 'C', 1), ('A', 'C', 1)]

graf_G = create_graph(graph_G)
graf_P = create_graph(graph_P)

M = adjaciency_matrix_graph()
for v in graf_P.vertices_list:
    M.insert_vertex(vertex(v.key))
for v in graf_G.vertices_list:
    M.insert_vertex(vertex(v.key))

M.matrix = [[0 for _ in range(len(graf_G.vertices_list))] for _ in range(len(graf_P.vertices_list))]

use = [0] * len(graf_G.vertices_list)
izo = []
wywolan = 0

wywolan = Ullman(use, 0, M, graf_G, graf_P, wywolan, izo)

print("Znalezione izomorfizmy przez Ullman:")
for match in izo:
    match.printGraph()
    print()
print(f"Liczba wywołań: {wywolan}")

use2 = [0] * len(graf_G.vertices_list)
izo2 = []
wywolan2 = 0
M0_list = getM0(graf_P, graf_G)
M0 = adjaciency_matrix_graph()
M0.matrix = M0_list


wywolan2 = Ullman2(use2, 0, M0, graf_G, graf_P, wywolan2, izo2)

print("\n\nZnalezione izomorfizmy przez Ullman 2.0:")
for match in izo2:
    match.printGraph()
    print()
print(f"Liczba wywołań Ullman2: {wywolan2}\n\n")




use3 = [0] * len(graf_G.vertices_list)
izo3 = []
wywolan3 = 0

wywolan3 = Ullman3(use3, 0, M0, graf_G, graf_P, wywolan3, izo3)
print("Znalezione izomorfizmy przez Ullman 3.0::")
for match in izo3:
    match.printGraph()
    print()
print(f"\nLiczba wywołań: {wywolan3}")
