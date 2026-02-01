#main
from grafy import *
import polska


def BFS(graph, start):
    visited = set()
    queue = [start]
    while queue:
        vertex = queue.pop(0)
        if vertex not in visited:
            yield vertex
            visited.add(vertex)
            neighbors = graph.neighbours(vertex)
            for neighbor, _ in neighbors:
                if neighbor not in visited:
                    queue.append(neighbor)

def DFS(graph, start):
    visited = set()
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            yield vertex
            visited.add(vertex)
            neighbors = graph.neighbours(vertex)
            for neighbor, _ in neighbors:
                if neighbor not in visited:
                    stack.append(neighbor)


def color_graph(graph, colors, method="DFS"):
    vertex_colors = {v: None for v in graph.vertices()}
    start_vertex_id = graph.vertices()[0]

    if method == "DFS":
        traversal_gen = DFS(graph, start_vertex_id)
    else:
        traversal_gen = BFS(graph, start_vertex_id)

    for vertex_id in traversal_gen:
        used_colors = set(
            vertex_colors[neighbor]
            for neighbor, _ in graph.neighbours(vertex_id)
            if vertex_colors[neighbor] is not None
        )
        for color in colors:
            if color not in used_colors:
                vertex_colors[vertex_id] = color
                break

    # Zwracamy kolor dla każdego regionu jako (nazwa, kolor)
    return [(graph.get_vertex(v).key, color) for v, color in vertex_colors.items()]


graph = adjaciency_matrix_graph()

for edge in polska.graf:
    for v in edge:
        graph.insert_vertex(vertex(v))
    graph.insert_edge(vertex(edge[0]), vertex(edge[1]), 1)

colors = color_graph(graph, ['red', 'green', 'blue', 'yellow'], BFS)

polska.draw_map(graph, colors)
