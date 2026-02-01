#Ullman

class vertex:
    def __init__(self, key):
        self.key = key

    def __eq__(self, other):
        return self.key == other.key

    def __hash__(self):
        return hash(self.key)

    def __repr__(self):
        return self.key


class adjaciency_matrix_graph:
    def __init__(self):
        self.matrix = []
        self.vertices_list = []

    def is_empty(self):
        return len(self.matrix) == 0

    def insert_vertex(self, vertex):
        if vertex not in self.vertices_list:
            self.vertices_list.append(vertex)
            self.matrix.append([0] * len(self.matrix))
            for row in self.matrix:
                row.append(0)

    def insert_edge(self, vertex1, vertex2, edge):
        if vertex1 in self.vertices_list and vertex2 in self.vertices_list:
            index1 = self.vertices_list.index(vertex1)
            index2 = self.vertices_list.index(vertex2)
            self.matrix[index1][index2] = edge
            self.matrix[index2][index1] = edge

    def delete_vertex(self, vertex):
        if vertex in self.vertices_list:
            index = self.vertices_list.index(vertex)
            del self.vertices_list[index]
            del self.matrix[index]
            for row in self.matrix:
                del row[index]

    def delete_edge(self, vertex1, vertex2):
        if vertex1 in self.vertices_list and vertex2 in self.vertices_list:
            index1 = self.vertices_list.index(vertex1)
            index2 = self.vertices_list.index(vertex2)
            self.matrix[index1][index2] = 0
            self.matrix[index2][index1] = 0

    def neighbors(self, vertex_id):
        neighbours = []
        if vertex_id < 0 or vertex_id >= len(self.matrix):
            return neighbours
        for i in range(len(self.matrix)):
            if self.matrix[vertex_id][i] != 0:
                neighbours.append((i, self.matrix[vertex_id][i]))
        return neighbours

    def vertices(self):
        return list(range(len(self.matrix)))

    def get_vertex(self, vertex_id):
        if 0 <= vertex_id < len(self.vertices_list):
            return self.vertices_list[vertex_id]
        return None

    def printGraph(self):
        for i in self.matrix:
            print(i)
    
    def transpose(self):
        transposed = adjaciency_matrix_graph()
        rows = len(self.matrix)
        cols = len(self.matrix[0]) if rows > 0 else 0

        for i in range(cols):
            transposed.insert_vertex(vertex(f"v{i}"))

        transposed.matrix = [[0 for _ in range(rows)] for _ in range(cols)]

        for i in range(rows):
            for j in range(cols):
                transposed.matrix[j][i] = self.matrix[i][j]

        return transposed

    
    def __eq__(self, other):
        if not isinstance(other, adjaciency_matrix_graph):
            return False
        if self.vertices_list != other.vertices_list:
            return False
        if self.matrix != other.matrix:
            return False
        return True



    def __mul__(self, other):
        if not isinstance(other, adjaciency_matrix_graph):
            raise TypeError("Obiekt mnożony musi być typu adjaciency_matrix_graph.")

        rows_self = len(self.matrix)
        cols_self = len(self.matrix[0]) if rows_self > 0 else 0

        rows_other = len(other.matrix)
        cols_other = len(other.matrix[0]) if rows_other > 0 else 0

        if cols_self != rows_other:
            raise ValueError(f"Nie można mnożyć macierzy: liczba kolumn pierwszej ({cols_self}) nie zgadza się z liczbą wierszy drugiej ({rows_other}).")

        result = adjaciency_matrix_graph()
        result.vertices_list = [vertex(v.key) for v in self.vertices_list] 

        result.matrix = [[0 for _ in range(cols_other)] for _ in range(rows_self)]

        for i in range(rows_self):
            for j in range(cols_other):
                value = 0
                for k in range(cols_self):
                    value += self.matrix[i][k] * other.matrix[k][j]
                result.matrix[i][j] = value

        return result




def create_graph(tuples_list):
    g = adjaciency_matrix_graph()
    for vertex1, vertex2, edge in tuples_list:
        v1 = vertex(vertex1)
        v2 = vertex(vertex2)
        g.insert_vertex(v1)
        g.insert_vertex(v2)
        g.insert_edge(v1, v2, edge)
    return g