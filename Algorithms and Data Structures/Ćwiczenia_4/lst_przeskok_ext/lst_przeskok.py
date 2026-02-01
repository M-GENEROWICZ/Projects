#les_przeskok
# Zaimplementuj listę z przeskokami (skip-list) poprzez stworzenie klasy zawierającej atrybut reprezentujący głowę listy (np. head) oraz metody:
# konstruktor z parametrem określającym maksymalną 'wysokość' elementu listy - powinien tworzyć pusty element listy, którego tablica wskazań na następne elementy będzie reprezentowała tablicę głów list na poszczególnych poziomach, ten element ma zostać przypisany do atrybutu head


# search - wyszukująca i zwracająca wartość odpowiadającą podanemu kluczowi (lub None)

# insert - wstawiająca daną wg podanego klucza - podczas szukania miejsca do wstawienia klucza powinna tu być tworzona lista  (tablica) zawierająca poprzedniki  znalezionego elementu  na każdym poziomie (znaleziony element to ten, którego klucz jest większy od klucza wstawianego elementu); dla poziomów, których znaleziony element nie posiada  w tablicy poprzedników powinna być wpisana głowa listy (np. head).

# remove - usuwająca daną o podanym kluczu

# __str__ -  wypisującą listę jako tablicę w postaci par (klucz:wartość) (należy wypisać 'poziom 0' listy) 


# Elementy listy również powinny być zaimplementowane jako klasa z atrybutami przechowującymi: klucz,  wartość (jakąś daną), liczbę poziomów oraz listę (tablicę) ze wskazaniami na następny element o rozmiarze równym liczbie poziomów.
# Do tworzenia elementów listy będzie przydatna funkcja/metoda losująca liczbę poziomów (jako metoda nie musi mieć parametru maxLevel, p zaś będziemy ustawiali na 0.5):
# def randomLevel(p, maxLevel):
#   lvl = 1   
#   while random.random() < p and lvl <maxLevel:
#         lvl = lvl + 1
#   return lvl

# W celach testowych przydatna  też będzie funkcja/metoda:  wypisująca całą listę (wszystkie poziomy) przez wypisanie kluczy i danych na każdym z poziomów . Proszę w tym celu zaadoptować poniższą funkcję:
#     def displayList_(self):
#         node = self.head.tab[0]  # pierwszy element na poziomie 0
#         keys = [ ]                        # lista kluczy na tym poziomie
#         while node is not None:
#             keys.append(node.key)
#             node = node.tab[0]

#         for lvl in range(self.max_level - 1, -1, -1):
#             print(f"{lvl}  ", end=" ")
#             node = self.head.tab[lvl]
#             idx = 0
#             while node is not None:
#                 while node.key > keys[idx]:
#                     print(end=5*" ")
#                     idx += 1
#                 idx += 1
#                 print(f"{node.key:2d}:{node.data:2s}", end="")
#                 node = node.tab[lvl]
#             print()


 
# W main-ie zainicjuj generator liczb pseudolosowych wartością 42 (random.seed(42))
# Następnie sprawdź działanie zaimplementowanej listy przez:
# utworzenie pustej listy
# użycie insert do wpisana do niej 15 danych (niech kluczami będą  kolejne liczby od 1, a wartościami - kolejne litery),
# wypisanie listy
# użycie search do wyszukania (i wypisania) danej o kluczu 2
# użycie insert do nadpisania wartości dla klucza 2 literą 'Z'
# użycie search do wyszukania (i wypisania) danej o kluczu 2
# użycie delete do usunięcia danych o kluczach 5, 6, 7
# wypisanie tablicy (poziom 0 listy)
# użycie insert do wstawienia  danej 'W' o kluczu 6
# wypisanie tablicy (poziom 0 listy)

# Dla końcowego sprawdzenia ponownie wykonaj powyższe operacje, ale tym razem wpisując 15 wartości w odwrotnej kolejności - od 15 do 1.

import random

def randomLevel(p, maxLevel):
    lvl = 1   
    while random.random() < p and lvl < maxLevel:
        lvl += 1
    return lvl

class elem:
    def __init__(self, klucz, wartosc, max_level, p = 0.5):
        self.klucz = klucz
        self.wartosc = wartosc
        self.level = randomLevel(p, max_level)
        self.tab = [None] * self.level




class skip_list_elem:
    def __init__(self, max_level):
        self.max_level = max_level
        self.head = [None] * self.max_level
        


    def search(self, klucz):
        current = self.head
        i = self.max_level - 1
        if current[0] is None:
            print("Lista jest pusta")
            return 
        while current[i] is None:
            i -= 1
        for j in range(i, -1, -1):    
            current = self.head[j]
            while current.klucz < klucz and j >= 0:
                while current.tab[j] is not None and current.tab[j].klucz < klucz:
                    current = current.tab[j]
                if current.tab[j] is None:
                    j -= 1
            if current.klucz == klucz:
                return current.wartosc
        
        print("Nie znaleziono elementu")
        return 
        

    def insert(self, klucz, wartosc):
        print(f"Wstawiam {klucz}:{wartosc}")

        new_elem = elem(klucz, wartosc, self.max_level)
        # Sprawdzenie, czy lista jest pusta
        if self.head[0] is None:
            for i in range(new_elem.level):
                self.head[i] = new_elem
                # new_elem.tab[i] = None (domyślnie i tak to jest None)
            return
        

        prev = [None] * new_elem.level
        # Szukanie miejsca do wstawienia nowego elementu
        for i in range(new_elem.level - 1, -1, -1):
            current = self.head
            if current[i] is not None:
                current = current[i]
                while current.tab[i] is not None and current.tab[i].klucz <= klucz:
                    current = current.tab[i]
            prev[i] = current
            if isinstance(current, elem) and current.klucz == klucz:
                # for i in range(new_elem.level):
                #     current.tab[i] = new_elem.tab[i]
                #     new_elem.tab[i] = current.tab[i]
                current.wartosc = wartosc
                return

            
        for i in range(new_elem.level):
            if not isinstance(prev[i], elem):
                new_elem.tab[i] = self.head[i]
                self.head[i] = new_elem
            else:
                new_elem.tab[i] = prev[i].tab[i]
                prev[i].tab[i] = new_elem


    def remove(self, klucz):
        current = self.head
        if current[0] is None:
            print("Lista jest pusta")
            return
        
        i = self.max_level - 1

        while current[i] is None:
            i -= 1
        if current[i].klucz > klucz and current[i] is not None:
            print("Nie znaleziono elementu do usunięcia")
            return
        current = current[i]
        while isinstance(current,elem):
            if current.klucz == klucz:
                hight = current.level
                break
            elif current.tab[i] is not None and current.tab[i].klucz <= klucz:
                current = current.tab[i]
            elif (current.tab[i] is None and current.tab[0].klucz < klucz) or (current.tab[i] is not None and current.tab[i].klucz > klucz):
                i -= 1
            else:
                print("Nie znaleziono elementu do usunięcia")
                return
        for i in range(hight):
            current = self.head
            if current[i].tab[i] is None:
                current[i] = None
            else:
                current = current[i]
                while current.tab[i].klucz <= klucz:
                    if current.tab[i].klucz == klucz:
                        if current.tab[i].tab[i] is not None:
                            current.tab[i] = current.tab[i].tab[i]
                        else:
                            current.tab[i] = None
                    else:
                        current = current.tab[i]


    def displayList_(self):
        current = self.head[0]
       
        node = self.head[0]  # pierwszy element na poziomie 0
        keys = [ ]           # lista kluczy na tym poziomie
        while node is not None:
            keys.append(node.klucz)
            node = node.tab[0]


        for lvl in range(self.max_level - 1, -1, -1):
            print(f"{lvl}  ", end=" ")
            node = self.head[lvl]
            idx = 0
            while node is not None:
                # print(f"klucz = {node.klucz:2d}", end="")
                while node.klucz > keys[idx]:
                    print(end=5*" ")
                    idx += 1
                idx += 1
                print(f"{node.klucz:2d}:{node.wartosc:2s}", end="")
                node = node.tab[lvl]
            print()



    def __str__(self):
        current = self.head[0]
        result = []
        while current is not None:
            result.append(f"{current.klucz}:{current.wartosc}")
            current = current.tab[0]
        return " -> ".join(result)