#biometria
import matplotlib.pyplot as plt
import cv2 
import numpy as np
import os
import copy

class Vertex:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return str((self.x, self.y)) 


class Edge:
    def __init__(self, V1 : Vertex, V2 : Vertex):
        self.start = V1
        self.end = V2
        self.l = self.length(self.start, self.end)
        self.phi = self.angle(self.start, self.end)

    def length(self, V1 : Vertex, V2 : Vertex):
        return np.sqrt(np.square(V1.x - V2.x) + np.square(V1.y - V2.y))

    def angle(self, V1: Vertex, V2: Vertex):
        return np.arctan2(V2.y - V1.y, V2.x - V1.x)

    def __repr__(self):
        return str((self.start, self.end, self.l, self.phi))
    



class BiometricGraph:
    def __init__(self):
        self.vertices_list = {}
        self.edges = {}

    def is_empty(self):
        return self.edges == {}

    def insert_vertex(self, vertex):
        if vertex in self.edges.keys():
            return
        self.edges[vertex] = {}

    def insert_edge(self, vertex1, vertex2):
        if vertex1 not in self.edges.keys() or vertex2 not in self.edges.keys():
            return
        if vertex2 in self.edges[vertex1].keys() or vertex1 in self.edges[vertex2].keys():
            return
        self.edges[vertex1][vertex2] = Edge(vertex1, vertex2)
        self.edges[vertex2][vertex1] = Edge(vertex2, vertex1)

    def delete_vertex(self, vertex):
        if vertex not in self.edges.keys():
            return
        self.edges.pop(vertex)
        for i in self.edges.keys():
            if vertex in self.edges[i].keys():
                self.edges[i].pop(vertex)

    def delete_edge(self, vertex1, vertex2):
        if vertex1 not in self.edges.keys() or vertex2 not in self.edges.keys():
            return
        if vertex2 not in self.edges[vertex1].keys() or vertex1 not in self.edges[vertex2].keys():
            return
        self.edges[vertex1].pop(vertex2)
        self.edges[vertex2].pop(vertex1)

    def neighbours(self, vertex_id):
        if vertex_id not in self.edges.keys():
            return []
        return self.edges[vertex_id].items()

    def vertices(self):
        return self.edges.keys()

    def get_vertex(self, vertex_id):
        return vertex_id
    
    def plot_graph(self, v_color, e_color):
        for v in self.vertices():
            y, x = v.y, v.x
            plt.scatter(x, y, c=v_color, s=10)
            for neighbor, _ in self.neighbours(v):
                yn, xn = neighbor.y, neighbor.x
                plt.plot([x, xn], [y, yn], color=e_color, linewidth=1)
        
    def transform(self, tx: float, ty: float, theta: float):
        new_graph = BiometricGraph()
        vertex_mapping = {}

        for v in self.vertices():
            x_shifted = v.x + tx
            y_shifted = v.y + ty

            x_new = x_shifted * np.cos(theta) + y_shifted * np.sin(theta)
            y_new = -x_shifted * np.sin(theta) + y_shifted * np.cos(theta)

            new_v = Vertex(x_new, y_new)
            vertex_mapping[v] = new_v
            new_graph.insert_vertex(new_v)

        for v in self.vertices():
            for u, _ in self.neighbours(v):
                v_new = vertex_mapping[v]
                u_new = vertex_mapping[u]

                if u_new not in new_graph.edges.get(v_new, {}):
                    new_graph.insert_edge(v_new, u_new)

        return new_graph
    


def fill_biometric_graph_from_image(img: np.ndarray, graph: BiometricGraph):
    row, col = img.shape
    for r in range(row):
        for c in range(col):
            if img[r, c] > 0:
                curr = Vertex(c, r)
                graph.insert_vertex(curr)

                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < row and 0 <= nc < col and img[nr, nc] > 0:
                            neighbor = Vertex(nc, nr)
                            graph.insert_vertex(neighbor)
                            graph.insert_edge(curr, neighbor)


def unclutter_biometric_graph(graph: BiometricGraph):
    to_remove = set()
    to_add = set()

    for v in list(graph.vertices()):
        degree = len(graph.neighbours(v))
        if degree != 2:
            for neighbor, _ in graph.neighbours(v):
                prev = v
                current = neighbor
                chain = []

                while True:
                    if len(graph.neighbours(current)) != 2:
                        break
                    next_candidates = [n for n, _ in graph.neighbours(current) if n != prev]
                    if len(next_candidates) != 1:
                        break
                    next_v = next_candidates[0]
                    chain.append(current)
                    prev, current = current, next_v

                if chain:
                    to_remove.update(chain)
                    to_add.add((v, current))

    for v in to_remove:
        graph.delete_vertex(v)

    for v1, v2 in to_add:
        graph.insert_edge(v1, v2)


def merge_near_vertices(graph: BiometricGraph, thr: float = 5):
    visited = set()
    merge_groups = []

    vertices = list(graph.vertices())

    for i, v1 in enumerate(vertices):
        if v1 in visited:
            continue
        group = [v1]
        visited.add(v1)

        for j in range(i + 1, len(vertices)):
            v2 = vertices[j]
            if v2 in visited:
                continue
            dist = np.hypot(v1.x - v2.x, v1.y - v2.y)
            if dist < thr:
                group.append(v2)
                visited.add(v2)

        if len(group) > 1:
            merge_groups.append(group)

    for group in merge_groups:
        mean_x = int(np.mean([v.x for v in group]))
        mean_y = int(np.mean([v.y for v in group]))
        new_vertex = Vertex(mean_x, mean_y)

        neighbors = set()
        for v in group:
            for n, _ in graph.neighbours(v):
                if n not in group:
                    neighbors.add(n)

        for v in group:
            graph.delete_vertex(v)

        graph.insert_vertex(new_vertex)
        for n in neighbors:
            graph.insert_edge(new_vertex, n)


def biometric_graph_registration(graph1: BiometricGraph, graph2: BiometricGraph, Ni: int, eps: float):
    edge_list_1 = [(v, n) for v in graph1.vertices() for n, _ in graph1.neighbours(v) if (v.x, v.y) < (n.x, n.y)]
    edge_list_2 = [(v, n) for v in graph2.vertices() for n, _ in graph2.neighbours(v) if (v.x, v.y) < (n.x, n.y)]

    pairs = []
    for (v1a, v1b) in edge_list_1:
        vec1 = np.array([v1b.x - v1a.x, v1b.y - v1a.y], dtype=float)
        len1 = np.linalg.norm(vec1)
        if len1 == 0:
            continue
        vec1 /= len1

        for (v2a, v2b) in edge_list_2:
            vec2 = np.array([v2b.x - v2a.x, v2b.y - v2a.y], dtype=float)
            len2 = np.linalg.norm(vec2)
            if len2 == 0:
                continue
            vec2 /= len2

            angle = np.arccos(np.clip(np.dot(vec1, vec2), -1.0, 1.0))
            pairs.append(((v1a, v1b, v2a, v2b), angle))

    pairs.sort(key=lambda x: x[1])
    top_pairs = pairs[:Ni]

    best_score = float('inf')
    best_graph1 = None
    best_graph2 = None

    for (v1a, v1b, v2a, v2b), _ in top_pairs:
        dx1, dy1 = -v1a.x, -v1a.y
        dx2, dy2 = -v2a.x, -v2a.y
        theta1 = np.arctan2(v1b.y - v1a.y, v1b.x - v1a.x)
        theta2 = np.arctan2(v2b.y - v2a.y, v2b.x - v2a.x)
        dtheta = (theta2 - theta1)

        g1 = copy.deepcopy(graph1)
        g2 = copy.deepcopy(graph2)

        g1 = g1.transform(dx1, dy1, -dtheta)
        g2 = g2.transform(dx2, dy2, 0)

        coords1 = [(v.x, v.y) for v in g1.vertices()]
        coords2 = [(v.x, v.y) for v in g2.vertices()]
        matched = 0
        unmatched2 = coords2.copy()

        for p1 in coords1:
            for i, p2 in enumerate(unmatched2):
                if np.hypot(p1[0] - p2[0], p1[1] - p2[1]) < eps:
                    matched += 1
                    unmatched2.pop(i)
                    break

        d = 1 - matched / np.sqrt(len(graph1.vertices()) * len(graph2.vertices()))
        if d < best_score:
            best_score = d
            best_graph1 = g1
            best_graph2 = g2

    return best_graph1, best_graph2
