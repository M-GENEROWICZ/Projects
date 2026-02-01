#main
from mdk import *
import graf_mst

def Kruskal(graph):
    mst = []
    edges = sorted(graph.edges, key=lambda e: e.weight)
    uf = Union_find(graph.vertices)

    for edge in edges:
        if not uf.same_component(edge.start, edge.end):
            uf.union(edge.start, edge.end)
            mst.append(edge)

    return mst



uf = Union_find([0, 1, 2, 3, 4])

uf.union(0, 1)
uf.union(3, 4)

print(uf.same_component(0, 1))  # True
print(uf.same_component(1, 2))  # False
print(uf.same_component(3, 4))  # True

print()
uf.union(2, 0)
print(uf.same_component(1, 4))  # False
print(uf.same_component(2, 1))  # True
print(uf.same_component(0, 1))  # True
print(uf.same_component(2, 0))  # True


graf = adjacency_list_graph()
for i in graf_mst.graf:
    v1 = vertex(i[0])
    v2 = vertex(i[1])
    graf.insert_vertex(v1)
    graf.insert_vertex(v2)
    graf.insert_edge(v1, v2, i[2])

krawędzie = []
dodane = set()

for v1 in graf.edges:
    for v2 in graf.edges[v1]:
        edge_tuple = tuple(sorted([v1.key, v2.key]))
        if edge_tuple not in dodane:
            weight = graf.edges[v1][v2]
            u = ord(v1.key) - ord('A')  
            v = ord(v2.key) - ord('A')
            krawędzie.append((weight, u, v))
            dodane.add(edge_tuple)

shell_sort(krawędzie)
max_label = max(max(u, v) for _, u, v in krawędzie)
uf = Union_find(list(range(max_label + 1)))

mst = []
for weight, u, v in krawędzie:
    if not uf.same_component(u, v):
        uf.union(u, v)
        mst.append((weight, u, v))

print("\nKrawędzie w drzewie rozpinającym (MST):")
for weight, u, v in mst:
    print(f"\t{chr(u + ord('A'))} -- {chr(v + ord('A'))} : {weight}")
