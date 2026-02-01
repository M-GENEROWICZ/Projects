# Zaimplementuj w języku Python drzewo binarne BST. Niech będzie zaimplementowane za pomocą dwóch klas: pierwsza klasa zawiera pole root wskazujące na korzeń drzewa (ang. root node), druga klasa reprezentuje węzeł drzewa i zawiera cztery pola: klucz, wartość oraz wskaźniki na dwa węzły dzieci (ang. child node) - prawe i lewe rozgałęzienie.

# Zaimplementuj poniższe funkcjonalności:
# konstruktor - tworzy obiekt reprezentujący drzewo z polem root ustawionym na None
# search - wyszukująca i zwracająca wartość odpowiadającą podanemu kluczowi (lub None)
# insert - wstawiająca daną wg podanego klucza, jeżeli element o takim kluczu istnieje, jego wartość powinna zostać nadpisana (funkcja pamięta poprzednika, patrz wykład)
# delete -  usuwająca daną o podanym kluczu
# print - wypisująca zawartość drzewa jako listę elementów ułożonych od najmniejszego do największego klucza wypisanych tak jak pokazano w przykładzie poniżej
# height - metoda zwracająca maksymalną wysokość od korzenia do węzła nieposiadającego kolejnych potomków (leaf node)  - najdłuższa ścieżka w drzewie

# Funkcja search wykonuje wyszukiwanie elementu w drzewie na podstawie klucza w wersji rekurencyjnej (może to być funkcja, która zawiera tylko wywołanie pomocniczej funkcji rekurencyjnej)
# Funkcja insert tworzy kolejne elementy drzewa na podstawie podanego klucza, prawe rozgałęzienie zawiera klucze większe niż klucz w węźle rodzic (parent node), lewe rozgałęzenie zawiera klucze mniejsze niż klucz w węźle rodzic.

# Funkcja delete usuwa element drzewa na podstawie podanego klucza. Należy uwzględnić trzy przypadki:
# usunięcie węzła, który nie posiada węzłów dzieci (child nodes)
# usunięcie węzła z jednym dzieckiem 
# usunięcie węzła, który posiada dwa węzły dzieci - usuwany węzeł zastępujemy minimalnym kluczem z prawego poddrzewa (ang. right subtree) - successor node
# Funkcja print_tree wypisująca całą strukturę drzewa w formie 2D (UWAGA: tak wypisywane drzewo jest przekręcone o 90 stopni - 'leży na lewym boku'):
#     def print_tree(self):
#         print("==============")
#         self.__print_tree(self.root, 0)
#         print("==============")

#     def __print_tree(self, node, lvl):
#         if node!=None:
#             self.__print_tree(node.right, lvl+5)

#             print()
#             print(lvl*" ", node.key, node.data)
     
#             self.__print_tree(node.left, lvl+5)
 

# W main-ie sprawdź działanie zaimplementowanego drzewa przez:

# utworzenie pustego drzewa BST
# dodanie kolejno elementy klucz:wartość -- {50:'A', 15:'B', 62:'C', 5:'D', 20:'E', 58:'F', 91:'G', 3:'H', 8:'I', 37:'J', 60:'K', 24:'L'}, tworząc drzewo o podanej strukturze, jak na rysunku: 

# wypisz drzewo 2D (funkcją print_tree)
# wyświetl zawartość drzewa jako listę elementów ułożonych od najmniejszego do największego klucza wypisanych w postaci klucz wartość - przykładowo powyższe drzewo powinno być wypisane tak:
# 3 H,5 D,8 I,15 B,20 E,24 L,37 J,50 A,58 F,60 K,62 C,91 G,

# znajdź klucz 24 i wypisz wartość
# zaktualizuj wartość "AA" dla klucza 20
# dodaj element 6:M
# usuń element o kluczu 62
# dodaj element 59:N
# dodaj element 100:P
# usuń element o kluczu 8
# usuń element o kluczu 15
# wstaw element 55:R
# usuń element o kluczu 50
# usuń element o kluczu 5
# usuń element o kluczu 24
# wypisz wysokość drzewa
# wyświetl zawartość drzewa jako listę elementów
# wyświetl drzewo 2D
# Efekt końcowy:

class elem:
    def __init__(self, klucz, wartosc):
        self.klucz = klucz
        self.wartosc = wartosc
        self.lewe = None
        self.prawe = None


class tree:
    def __init__(self):
        self.root = None

    def search(self, klucz):
        if self.root is None:
            return None
        else:
            return self.__search(self.root, klucz)
    
    def __search(self, node, klucz):
        if node is None:
            return None
        if node.klucz == klucz:
            return node.wartosc
        elif klucz < node.klucz:
            return self.__search(node.lewe, klucz)
        elif klucz > node.klucz:
            return self.__search(node.prawe, klucz)
    
    def insert(self, klucz, wartosc):
        if self.root is None:
            self.root = elem(klucz, wartosc)
            return
        parent = None
        is_left = None
        current = self.root
        while current is not None:
            parent = current
            if klucz < current.klucz:
                current = current.lewe
                is_left = True
            elif klucz > current.klucz:
                current = current.prawe
                is_left = False
            else:
                current.wartosc = wartosc
                return
        new_elem = elem(klucz, wartosc)
        if is_left:
            parent.lewe = new_elem
        else:
            parent.prawe = new_elem

    def delete(self, klucz):
        if self.root is None:
            return
        parent = None
        current = self.root
        is_left = None
        while current is not None and current.klucz != klucz:
            parent = current
            if klucz < current.klucz:
                current = current.lewe
                is_left = True
            else:
                current = current.prawe
                is_left = False
        
        if current is None:
            print("Nie znaleziono elementu")
            return
        if current.lewe is None and current.prawe is None:
            if parent is None:
                self.root = None
            elif is_left:
                parent.lewe = None
            else:
                parent.prawe = None
        elif current.lewe is None:
            if parent is None:
                self.root = current.prawe
            elif is_left:
                parent.lewe = current.prawe
            else:
                parent.prawe = current.prawe
        elif current.prawe is None:
            if parent is None:
                self.root = current.lewe
            elif is_left:
                parent.lewe = current.lewe
            else:
                parent.prawe = current.lewe
        else:
            successor = current.prawe
            successor_parent = current
            while successor.lewe is not None:
                successor_parent = successor
                successor = successor.lewe
            
            if successor_parent == current:
                current.klucz = successor.klucz
                current.wartosc = successor.wartosc
                current.prawe = successor.prawe
            else:
                current.klucz = successor.klucz
                current.wartosc = successor.wartosc
                successor_parent.lewe = successor.prawe
                
            


    def height(self):
        print(self.__height(self.root))
    
    def __height(self, node):
        if node is None:
            return 0
        left_height = self.__height(node.lewe)
        right_height = self.__height(node.prawe)
        return max(left_height, right_height) + 1
    
    def print_tree(self):
        print("==============")
        self.__print_tree(self.root, 0)
        print("==============")

    def __print_tree(self, node, lvl):
        if node!=None:
            self.__print_tree(node.prawe, lvl+5)

            print()
            print(lvl*" ", node.klucz, node.wartosc)
     
            self.__print_tree(node.lewe, lvl+5)
 

    def print(self):
        print(self.__print(self.root)[:-1])
        

    def __print(self, node):
        if node is None:
            return ""
        left_str = self.__print(node.lewe)
        right_str = self.__print(node.prawe)
        return left_str + str(node.klucz) + ":" + str(node.wartosc) + "," + right_str