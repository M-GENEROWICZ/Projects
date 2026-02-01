#mdk
#  Segmentacja - zastosowanie dla prostego obrazu
# Pomysł segmentacji z wykorzystaniem MST polega na wyszukaniu w drzewie krawędzi o największej wadze oraz jej usunięciu. Wtedy uzyskamy dwa odrębne drzewa, o potencjalnie różnych właściwościach. Zademonstrujemy to na bardzo prostym przykładzie obrazu binarnego sample.png, ponieważ działanie metody na obrazach rzeczywistych nie jest “oczywiste”.


# Implementacja (wymaga zainstalowania biblioteki openCV):

# tworzymy pusty graf i wczytujemy obraz (przykładowo: I = cv2.imread('sample.png',cv2.IMREAD_GRAYSCALE)),

# dla każdego piksela (wierzchołka) dodajemy do grafu krawędzie łączące go z wszystkimi  8-ma sąsiednimi pikselami (wierzchołkami).  Dla uproszczenia można pominąć piksele brzegowe (choć jak ktoś “ma zacięcie”, to proszę zbudować pełną reprezentację). Kluczem wierzchołka (piksela) niech będzie jego indeks w obrazie:  XX*j+i, gdzie XX - szerokość obrazu (liczba kolumn), a  j oraz i to współrzędne piksela. Wagą każdej krawędzi ma być modułu z różnicy jasności pikseli 'incydentnych'.

# wykonujemy drzewo MST metodą Prima,

# znajdujemy i usuwamy krawędź o najwyższej wadze w całym drzewie,

# wizualizujemy oba drzewa (ich korzeniami będą wierzchołki incydentne usuniętej krawędzi):

# tworzymy macierz (obraz wynikowy) (przykładowo: IS = np.zeros((YY,XX),dtype='uint8') )

# implementujemy prostą trawersację grafu - np. z wykorzystaniem stosu, kolejki lub rekurencyjną  (nie ma to większego znaczenia w tym przypadku),

# uruchamiamy przejścia po obu drzewach - zaczynamy od wierzchołków, które łączyła usunięta krawędź. Niech każde przeszukanie 'pokoloruje' piksele odpowiadające odwiedzanym wierzchołkom jednym 'kolorem' (proszę jako 'kolor' ustalić dwa poziomy szarości - np. 100 i 200)

# z “napotkanych” wierzchołków odczytujemy współrzędne piksela (y = klucz//XX, x = klucz % XX) i pod te współrzędne wpisujemy "kolor" do obrazu wyjściowego

# obraz wyświetlamy (przykładowo: cv2.imshow("Wynik",IS) oraz cv2.waitKey() )

import cv2
import numpy as np
import matplotlib.pyplot as plt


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


