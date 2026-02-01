#pmp
class Edge:
    def __init__(self, cap, dir):
        self.reszt = dir
        self.flow = 0
        if self.reszt == False:
            self.cap = cap
            self.free = cap
        else:
            self.free = 0
            self.cap = 0

    def __repr__(self):
        return str((self.cap, self.flow, self.free, self.reszt))
    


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
        if vertex2 not in self.edges[vertex1]:
            self.edges[vertex1][vertex2] = Edge(edge, False)
        if vertex1 not in self.edges[vertex2]:
            self.edges[vertex2][vertex1] = Edge(edge, True)

        
        self.edges[vertex1][vertex2] = Edge(edge, False)
        self.edges[vertex2][vertex1] = Edge(edge, True)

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

    def get_edge(self, vertex1_id, vertex2_id):
        return self.edges[vertex1_id][vertex2_id]