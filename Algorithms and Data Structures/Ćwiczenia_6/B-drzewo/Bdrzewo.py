#B-drzewo
# Zaimplementuj w języku Python uproszczoną wersję b-drzewa. Należy zaimplementować jedynie funkcję insert dodającą element do drzewa. Ponadto dla uproszczenia założymy, że:
# maksymalna liczba elementów w węźle jest nieparzysta (a więc pełny węzeł ma parzystą liczbę potomków). 
# dodawanymi elementami będą same klucze (pomijamy dane, które zazwyczaj towarzyszą kluczom)
# w wypadku, gdy węzeł, do którego ma być dodany element, jest pełny następuje jego podział (nie ma próby przesunięcia elementów do sąsiednich węzłów) 
# nie sprawdzamy czy próbujemy wstawić już istniejący klucz 
# Możliwa implementacja - dwie klasy: 
# pierwsza klasa zawiera pole  wskazujące na korzeń drzewa, pole zawierające maksymalną liczbę potomków (lub maksymalną liczbę elementów w węźle) ustawiane przy tworzeniu obiektu tej klasy oraz metodę insert dodającą klucz i metodę wypisującą drzewo
# druga klasa zawiera dwa pola: keys (lista kluczy), children (lista potomków).
# W omawianej tu implementacji metoda insert zwraca informację czy wstawianie klucza spowodowało podział potomka (parę - element środkowy z podziału i utworzony w jego trakcie węzeł)
# Metoda insert zaczyna od przeszukania aktualnego węzła w poszukiwaniu klucza większego od wstawianego. Po znalezieniu sprawdza czy aktualny węzeł jest liściem :
#  - jeżeli tak dodaje klucz (warto tu zrobić osobną funkcję dodającą do węzła - jest ona opisana poniżej), 
#  - jeżeli nie - woła się rekurencyjnie dla 'lewego potomka' znalezionego klucza (w wypadku gdy wstawiany klucz jest większy od wszystkich w węźle to będzie to ostatni potomek)
# Po powrocie z rekurencji może się okazać, że potomek do którego przeszliśmy został podzielony -  tak więc należy dodać do aktualnego węzła środkowy klucz z podziału i wskazanie na nowo-utworzony węzeł (ta sama funkcja dodająca do węzła co w poprzednim przypadku)
# Funkcja dodająca do węzła otrzymuje jako parametry dodawany klucz oraz ewentualne wskazanie na nowo-utworzony węzeł ze swego poprzedniego wywołania. Musi ona sprawdzić, czy węzeł nie jest pełny (jeżeli tak to podzielić go przepisując zarówno keys jak i children) i wpisać w odpowiednie miejsce klucz (do listy keys) oraz ewentualne wskazanie na potomka (do listy children). Jeżeli nastąpił podział funkcja zwraca środkowy klucz z podziału i wskazanie na utworzony w nowy węzeł. Jeżeli podziału nie było - można zwrócić None.

# Na koniec metody insert należy sprawdzić, czy nie nastąpiło podzielenie root-a - wtedy trzeba utworzyć nowego roota z jednym elementem (środkiem podziału) i wskazaniami na węzeł utworzony w podziale i na 'starego' root-a.
   

# Poniższe funkcje mogą się przydać w tworzeniu metody wypisującej drzewo. Założono tu, że struktura danych opisująca węzeł to klasa zawierająca pola:
# keys - tablica (lista) kluczy
# children -  tablica (lista) potomków
# size - liczba elementów w tablicy keys
# oraz, że liście też posiadają listę dzieci (wszystkie==None)

#     def print_tree(self):
#         print("==============")
#         self._print_tree(self.root, 0)
#         print("==============")

#     def _print_tree(self, node, lvl):
#         if node!=None:
#             for i in range(node.size+1): 	                	
#                 self._print_tree(node.children[i], lvl+1)
#                 if i<node.size:
#                     print(lvl*'  ', node.keys[i])	

# Oczywiście powyższe metody trzeba dostosować do własnej implementacji.

# W main-ie:
# utwórz puste drzewo o maksymalnej liczbie potomków równej 4
# dodaj do niego elementy (będące jednocześnie kluczami) po kolei z listy: [5, 17, 2, 14, 7, 4, 12, 1, 16, 8, 11, 9, 6, 13, 0, 3, 18 , 15, 10, 19]
# wyświetl drzewo
# utwórz drugie puste drzewo, dodaj do niego 20 kolejnych liczb od 0 do 19 (będą to te same liczby co w liście ale dodane w kolejności rosnącej)
# wyświetl stworzone drzewo (zauważ jak różni się od poprzedniego)
# dodaj do drugiego drzewa kolejne liczby od 20 do 199, wyświetl drzewo (zauważ jak wzrosła jego wysokość)
# utwórz trzecie puste drzewo o maksymalnej liczbie potomków równej 6, dodaj do niego te same liczby co do drugiego drzewa (od 0 do 199) i wyświetl go (zauważ jak zmalała jego wysokość)

class elem:
    def __init__(self, numofchil):
        self.key = [None] * (numofchil - 1)
        self.children = [None] * numofchil

class Btree:
    def __init__(self, numofchil):
        self.root = None
        self.numofchil = numofchil

    #funkcje pomocnicze
    def is_leaf(self, node):
        for i in range(self.numofchil):
            if node.children[i] is not None:
                return False
        return True
    
    def look_place(self, node, key):
        for i in range(self.numofchil - 1):
            if node.key[i] is None or node.key[i] > key:
                return i
        return self.numofchil - 1
    
    def is_full(self, node):
        if None in node.key:
                return False
        return True        
    
    #dodawanie do liścia
    def add2leaf(self, key, node):
        l_node, mid, r_node = [None] * 3
        place = self.look_place(node, key)
        if self.is_full(node) == True:
            l_node, mid, r_node = self.divcon(node)
            # print("Podział na pół")
            if key < mid:
                node = l_node
            else:
                node = r_node
            place = self.look_place(node, key)
        node.key = node.key[:place]+[key]+node.key[place:-1]
        return l_node, mid, r_node

    #rekurencja
    def add2node(self, key, node):
        mid_prev = None
        #schodzenie do liści
        if self.is_leaf(node) == False:
            place = self.look_place(node, key)
            # print('Dziecko dla zwróconego place', node.key[place], node.children[place], node.children[3])
            l_node_prev, mid_prev, r_node_prev = self.add2node(key, node.children[place])

        #Dojście do liścia
        else:
            return self.add2leaf(key, node)
        
        #teoretycznie funkcja się wykręci do końca i zakończy przy tym warunku
        l_node, mid, r_node = [None] * 3
        if mid_prev is None:
            return l_node, mid, r_node
        
        #gdy wcześniej zabrakło miejsca
        key = mid_prev
        half_numofchil = self.numofchil//2
        if self.is_full(node) == True:
            # print("Podział noda na pół")
            l_node, mid, r_node = self.divcon(node)
            if key < mid:
                place = self.look_place(l_node, key)
                l_node.children = node.children[:place] + [l_node_prev] + [r_node_prev] + node.children[place+1:half_numofchil] + [None] * half_numofchil
                r_node.children = node.children[half_numofchil:] + [None] * (half_numofchil + 1)
                node = l_node
            else:
                place = self.look_place(r_node, key)
                l_node.children = node.children[:half_numofchil] + [None] * (half_numofchil + 1)
                r_node.children = node.children[(half_numofchil):half_numofchil + place] + [l_node_prev] + [r_node_prev] + node.children[half_numofchil + place+1:] + [None] * half_numofchil
                node = r_node
        else: 
            node.children = node.children[:place] + [l_node_prev] + [r_node_prev] + node.children[(place + 1):-1]
        node.key = node.key[:place]+[key]+node.key[place:-1] 
        return  l_node, mid, r_node

    #podział noda na dwa        
    def divcon(self, node):
        half = (self.numofchil // 2) - 1
        l_node = elem(self.numofchil)
        r_node = elem(self.numofchil)
        l_node.key = node.key[:half] + [None] * (half + 1)
        r_node.key = node.key[(half+1):] + [None] * (half + 1)
        mid = node.key[half]
        return l_node, mid, r_node



    
    def insert(self, key):
        if self.root == None:
            self.root = elem(self.numofchil)
            self.root.key[0] = key
            # print('Stworzenie drzewa')
            return
        l_node, mid, r_node = self.add2node(key, self.root)
        
        if mid != None:
            new_root = elem(self.numofchil)
            new_root.key[0] = mid
            self.root = new_root
            self.root.children[0] = l_node
            self.root.children[1] = r_node
            # print()
            # print("Nowy root", self.root.key)


    
    def print_tree(self):
        print("==============")
        self._print_tree(self.root, 0)
        print("==============")

    def _print_tree(self, node, lvl):
        if node!=None:
            for i in range(self.numofchil): 	                	
                self._print_tree(node.children[i], lvl+1)
                if i+1<self.numofchil:
                    print(lvl*'  ', node.key[i])	