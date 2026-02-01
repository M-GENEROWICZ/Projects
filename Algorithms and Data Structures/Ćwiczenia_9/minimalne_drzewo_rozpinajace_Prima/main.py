#main
from mdr_Prima import *
import graf_mst

def Prim(graf):
    MST = adjacency_list_graph()
    v = list(graf.vertices())[0]
    MST.insert_vertex(v)
    while v.intree == False:
        v.intree = True
        neibours = [x[0] for x in list(graf.neighbours(v))]
        for i in graf.vertices():
            if i in neibours:
                j = graf.edges[v][i]
                if i.intree == False and j < i.distance:
                    i.distance = j
                    i.parent = v
            # if j < i.distance and i.intree == False:
            #     i.distance = j
            #     i.parent = v
            #     test = i
        min_distance = float('inf')
        for i in graf.vertices():
            if i.intree == False and i.distance < min_distance:
                v = i
                min_distance = i.distance
        MST.insert_vertex(v)
        MST.insert_edge(v, v.parent, v.distance)
    return MST

graf = adjacency_list_graph()
for i in graf_mst.graf:
    v1 = vertex(i[0])
    v2 = vertex(i[1])
    graf.insert_vertex(v1)
    graf.insert_vertex(v2)
    graf.insert_edge(v1, v2, i[2])
    
graf.printGraph()
MST = Prim(graf)
MST.printGraph()