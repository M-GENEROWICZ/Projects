#includ
class vertex:
    def __init__(self, key, parent = None, distance = float('inf'), intree = False, brightness = 0):
        self.key = key
        self.brightness = brightness
        self.parent = parent 
        self.distance = distance
        self.intree = intree

    def __eq__(self, other):
        return self.key == other.key

    def __hash__(self):
        return hash(self.key)

    def __repr__(self):
        return self.key


# class adjaciency_matrix_graph:

#     def __init__(self):
#         self.matrix = []
#         self.vertices_list = []

#     def is_empty(self):
#         return self.vertices_list == []

#     def insert_vertex(self, vertex):
#         for i in self.vertices_list:
#             if i == vertex:
#                 return
#         self.vertices_list.append(vertex)
#         for row in self.matrix:
#             row.append(0)
#         self.matrix.append([0] * len(self.vertices_list))

#     def insert_edge(self, vertex1, vertex2, edge = 1):
#         if vertex1 not in self.vertices_list or vertex2 not in self.vertices_list:
#             return
#         index1 = self.vertices_list.index(vertex1)
#         index2 = self.vertices_list.index(vertex2)
#         if self.matrix[index1][index2] != 0 or self.matrix[index2][index1] != 0:
#             return
#         self.matrix[index1][index2] = edge
#         self.matrix[index2][index1] = edge

#     def delete_vertex(self, vertex):
#         if vertex not in self.vertices_list:
#             return
#         index = self.vertices_list.index(vertex)
#         del self.vertices_list[index]
#         del self.matrix[index]
#         for row in self.matrix:
#             del row[index]
#         print(self.vertices_list)
#         for i in range(len(self.matrix)):
#             for j in range(len(self.matrix[i])):
#                 print(self.matrix[i][j], end=' ')
#             print()

#     def delete_edge(self, vertex1, vertex2):
#         if vertex1 not in self.vertices_list or vertex2 not in self.vertices_list:
#             return
#         index1 = self.vertices_list.index(vertex1)
#         index2 = self.vertices_list.index(vertex2)
#         if self.matrix[index1][index2] == 0 and self.matrix[index2][index1] == 0:
#             return
#         self.matrix[index1][index2] = 0
#         self.matrix[index2][index1] = 0

#     def neighbours(self, vertex_id):
#         lista_par = []
#         for i in range(len(self.matrix)):
#             if self.matrix[vertex_id][i] != 0:
#                 lista_par.append((i, self.matrix[vertex_id][i]))
#         return lista_par

#     def vertices(self):
#         vertex_list = []
#         for i in self.vertices_list:
#             vertex_list.append(self.vertices_list.index(i))
#         return vertex_list

#     def get_vertex(self, vertex_id):
#         if vertex_id < 0 or vertex_id >= len(self.vertices_list):
#             return None
#         return self.vertices_list[vertex_id]
        

class adjacency_list_graph:
    def __init__(self):
        self.vertices_list = {}
        self.edges = {}


    def is_empty(self):
        return self.edges == {}

    def insert_vertex(self, vertex):
        if vertex in self.edges.keys():
            return
        self.edges[vertex] = {}

    def insert_edge(self, vertex1, vertex2, edge = 1):
        if vertex1 not in self.edges.keys() or vertex2 not in self.edges.keys():
            return
        if vertex2 in self.edges[vertex1].keys() or vertex1 in self.edges[vertex2].keys():
            return
        self.edges[vertex1][vertex2] = edge
        self.edges[vertex2][vertex1] = edge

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
    
    def printGraph(self):
        print("------GRAPH------")
        for v in self.vertices():
            print(v, end = " -> ")
            for (n, w) in self.neighbours(v):
                print(n, w, end=";")
            print()
        print("-------------------")