#main
from grafy import *
import polska 

print(polska.graf)
wojewodztwa = [vertex(x) for x in polska.slownik.keys()]
graf_1 = adjaciency_matrix_graph()
graf_2 = adjacency_list_graph()

for i in wojewodztwa:
    graf_1.insert_vertex(i)
    graf_2.insert_vertex(i)

for i in polska.graf:
    v1, v2 = i
    v1 = vertex(v1)
    v2 = vertex(v2)
    graf_1.insert_edge(v1, v2)
    graf_2.insert_edge(v1, v2)

graf_1.delete_vertex(vertex('K'))
graf_2.delete_vertex(vertex('K'))

graf_1.delete_edge(vertex('W'), vertex('E'))
graf_2.delete_edge(vertex('W'), vertex('E'))

polska.draw_map()
polska.draw_map(graf_1)
polska.draw_map(graf_2)
