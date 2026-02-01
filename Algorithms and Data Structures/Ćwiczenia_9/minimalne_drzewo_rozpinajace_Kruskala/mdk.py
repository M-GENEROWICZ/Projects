#MDK
# Union-Find
# Potrzebujemy struktury, która dla ustalonego zbioru (tu grafu/drzewa) przechowuje podział na mniejsze, rozłączne zbiory (sub-grafy/sub-drzewa). Opis problemu można również znaleźć na Wikipedii. W kontekście algorytmu Kruskala potrzebne są dwie operacje:
# same_component(v,w) - czy wierzchołki v i w są w tym samym sub-drzewie,
# merge_component(C1,C2) - połączyć dwa pod-drzewa (zbiory) poprzez dodanie łączącej ich krawędzi.
# W naszym przypadku każdy z pod-zbiorów reprezentowany będzie jako “wsteczne” drzewo - poszczególne elementy wskazują “w stronę” korzenia. Jednocześnie etykieta korzenia (root) jest też etykietą całego pod-drzewa. Dodatkowo, każdy element “pamięta” rozmiar pod-drzewa, którego jest lokalnym korzeniem. Wymienione funkcjonalności można uzyskać z wykorzystaniem dwóch tablic (list).
# Struktura Union-Find udostępnia dwie operacje (jak sama nazwa wskazuje:)):

# Find(v) - znajdź korzeń dla elementu v (co oznacza przejście od elementu “w górę” do korzenia)

# Union(u,v) - połącz korzeń elementu u z korzeniem elementu v.


# Musimy teraz zadbać o to, aby czas dla dowolnej liczby operacji Find i Union był jak najmniejszy. Wpływ na to ma wysokość drzewa. Należy przy tym zwrócić uwagę, że drzewa mogą dość łatwo stać się niezrównoważone, a kontrolę nad tym mamy poprzez wybór, który z dwóch dotychczasowych korzeni, będzie korzeniem połączonego drzewa.

# Tu ustalamy, że mniejsze pod-drzewo stanie się elementem większego pod-drzewa. Dlaczego? Dla większego pod-drzewa wysokość (poziom) wszystkich elementów zostaje taki sam, a dla mniejszego zwiększa się o jeden (dodajemy korzeń). Stąd wysokość zmienia się dla mniejszej liczby elementów.


# Implementacja:

# tworzymy klasę, w trakcie inicjalizacji tworzymy trzy zmienne - dwie wspomniane listy (wskaźnik na rodzica - p, oraz wielkość - size) oraz n - rozmiar struktury. Listy inicjujemy: p - numerem wierzchołka, size - 1.

# implementujemy metodę find(v) - jeśli root(v) == v to znaczy, że v jest korzeniem i zwracamy v, w przeciwnym wypadku, rekurencyjnie szukamy korzenia,

# implementujemy metodę union_sets(s1,s2) - na początku wyznaczamy korzenie dla s1 i s2, jeśli są one równe, oznacza to, że elementy są w tym samym pod-zbiorze i nic nie musimy robić. W przeciwnym przypadku sprawdzamy rozmiary pod-drzew, które mamy łączyć - zgodnie z opisem, mniejsze podpinamy pod większe (odpowiedni zapis w p) oraz uaktualniamy size.

# implementujemy metodę same_component(s1,s2) - sprawdzamy, czy korzeń s1 == korzeń s2.


# Prosty test:

# Stwórzmy sobie zbiór 5 wierzchołków i przeprowadźmy kilka testów. Połączmy np. 1-2 i 4-5. Sprawdźmy, czy są połączone 1-2, 2-3, 4-5. Połączmy 3-1 i ponownie sprawdźmy. Jeśli wszystko działa poprawnie, to przechodzimy do kolejnego kroku.


# Implementacja algorytmu Kruskala:

# tworzymy graf testowy (podobnie jak w podstawowym zadaniu), wykorzystujemy rozwijaną strukturę - można przenieść do osobnego pliku,

# pobieramy listę krawędzi i sortujemy ją

# tworzymy strukturę Union-Find o takiej liczbie wierzchołków jak mamy w grafie - tu ew. może być potrzebne dodanie prostej funkcji do klasy opisującej graf,

# w pętli po liście krawędzi:

# pobieramy kolejną krawędź i sprawdzamy, czy wierzchołki są w tym samym pod-zbiorze,

# jeśli nie, to łączymy oba pod-drzewa.


# Uwaga. Należy zaimplementować “przekodowanie” etykiet z grafu (duże litery alfabetu) na liczby - np. wykorzystać wartość kodu ASCII. Sprawdźmy, czy otrzymaliśmy poszukiwaną listę krawędzi.

class Union_find:
    def __init__(self, lst):
        self.parent = lst.copy()
        self.rank = [1] * len(lst)  # startowy rank = 0 dla każdego elementu
        self.elems = len(lst)

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])  # kompresja ścieżki
        return self.parent[u]

    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)

        if root_u != root_v:
            if self.rank[root_u] > self.rank[root_v]:
                self.parent[root_v] = root_u
            elif self.rank[root_u] < self.rank[root_v]:
                self.parent[root_u] = root_v
            else:
                self.parent[root_v] = root_u
                self.rank[root_u] += 1  # zwiększamy rank tylko przy zrównaniu

    def same_component(self, u, v):
        return self.find(u) == self.find(v)
    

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


def h_tab_create(N):
    h_tab = []
    k = 1
    while (3**k - 1) // 2 < N // 3:
        h_tab.append((3**k - 1) // 2)
        k += 1
    return h_tab


def shell_sort(tab2sort):
    N = len(tab2sort)
    h_tab = h_tab_create(N)
    h_tab.reverse()
    for h in h_tab:
        for j in range(h):
            for k in range(j, N, h):
                for l in range(k, j, -h):
                    if tab2sort[l] < tab2sort[l-h]:
                        tab2sort[l], tab2sort[l-h] = tab2sort[l-h], tab2sort[l]
                    else:
                        break

    return tab2sort