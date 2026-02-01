#main
from pmp_Forda_Fulkersona import *

def BFS(graf, start, end):
    visited = [start]
    parent = {}
    queue = [start]
    while queue and end not in visited:
        current = queue.pop(0)
        for neighbor, _ in graf.neighbours(current):
            if neighbor not in visited and graf.edges[current][neighbor].free > 0:
                visited.append(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
                if neighbor == end:
                    break
    return parent


def smallest_cap(graf, parent, start, end):
    min_cap = float('inf')
    current = end
    if current not in parent:
        return None
    while current != start:
        prev = parent[current]
        cap = graf.edges[prev][current].free
        if cap < min_cap:
            min_cap = cap
        current = prev
    return min_cap

def path_update(graf, parent, start, end, flow):
    current = end
    while current != start:
        prev = parent[current]
        graf.edges[prev][current].flow += flow
        graf.edges[prev][current].free -= flow
        graf.edges[current][prev].flow -= flow
        graf.edges[current][prev].free += flow
        current = prev

def max_flow(graf, end):
    total_flow = 0
    for vertex in graf.edges[end]:
        total_flow += graf.edges[vertex][end].flow
    return total_flow

def flow(graf, vert):
    total_flow = 0
    for vertex in graf.edges[vert]:
        val = graf.edges[vertex][vert].flow
        if val > 0:
            total_flow += val
    return total_flow

def calculate(graph, start, end,  special):
    
    graf = adjacency_list_graph()
    for i in graph:
        v1 = vertex(i[0])
        v2 = vertex(i[1])
        graf.insert_vertex(v1)
        graf.insert_vertex(v2)
        graf.insert_edge(v1, v2, i[2])

    sm_cap = 0
    while sm_cap != None:
        parent = BFS(graf, start, end)
        sm_cap = smallest_cap(graf, parent, start, end)
        if sm_cap is None or sm_cap <= 0:
            break
        path_update(graf, parent, start, end, sm_cap)
    print(f"Max flow from {start.key} to {end.key} is: {max_flow(graf, end)}")
    graf.printGraph()
    print(f"Flow through {special.key} is: {flow(graf, special)}\n\n")



graf1 = [('S', 'U', 2),
        ('S', 'V', 1),
        ('U', 'T', 1),
        ('U', 'V', 3),
        ('V', 'T', 2)]


graf2 = [('s', 'a', 16),
        ('s', 'c', 13),
        ('a', 'c', 10),
        ('a', 'b', 12),
        ('b', 'c', 9),
        ('b', 't', 20),
        ('c', 'd', 14),
        ('d', 'b', 7),
        ('d', 't', 4)]

graf3 = [('s', 'a', 3),
         ('s', 'c', 3),
         ('a', 'b', 4),
         ('b', 's', 3),
         ('b', 'c', 1),
         ('b', 'd', 2),
         ('c', 'e', 6),
         ('c', 'd', 2),
         ('d', 't', 1),
         ('e', 't', 9)]

graf4 = [('s', 'a', 3),
         ('s', 'd', 2),
         ('a', 'b', 4),
         ('b', 'c', 5),
         ('c', 't', 6),
         ('a', 'f', 3),
         ('f', 't', 3),
         ('d', 'e', 2),
         ('e','f',2)]


start = vertex('S')
end = vertex('T')
special = vertex('U')
calculate(graf1, start, end, special)


start = vertex('s')
end = vertex('t')
special = vertex('a')
calculate(graf2, start, end, special)

calculate(graf3, start, end, special)

calculate(graf4, start, end, special)

