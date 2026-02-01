#heap_sort

# Celem ćwiczenia jest implementacja dwóch metod sortowania - przez kopcowanie (ang. heapsort) oraz przez wybieranie (ang. selection sort).

# 1. Możliwym (ale nie wykorzystanym przez nas) sposobem użycia kopca do posortowania tablicy  jest  wstawienie danych z nieposortowanej tablicy do kopca, a następnie zdejmowanie ich z wierzchołka i wstawianie z powrotem  do tablicy, która w ten sposób zostanie posortowana.

# To podejście wymaga jednak dodatkowej pamięci na kopiec. W tym ćwiczeniu spróbujemy dokonać sortowania kopcowego w miejscu czyli BEZ dodatkowej pamięci. Do tego wykorzystamy kod napisany w ćwiczeniu dotyczącym kolejki priorytetowej. Napisane do tej pory metody będą wymagały jedynie niewielkich zmian.

# Proszę o skopiowanie rozwiązania sprzed tygodnia. Zaczniemy od uzupełnienia konstruktora klasy reprezentującej kopiec o parametr zawierający tablicę elementów do posortowania (jako parametr z wartością domyślną None). Przekazana tablica powinna zostać przypisana do atrybutu przechowującego tablicę z kopcem - na poprzednich zajęciach była to zapewne pusta lista. Teraz pusta lista ma być przypisywana tylko jeżeli argument konstruktora jest None-m. W przeciwnym wypadku konstruktor powinien w przekazanej tablicy utworzyć kopiec. Robimy to następująco:

# Już powinniśmy dysponować metodą naprawiającą kopiec przesuwającą korzeń w dół drzewa (używaną w dequeue). Jeżeli, wbrew instrukcji, ktoś nie wydzielił tej metody w zadaniu z kolejką priorytetową, musi to zrobić teraz.
# Wydzieloną metodę wystarczy wywołać dla wszystkich węzłów nie będących liśćmi, co spowoduje ich przesunięcie we właściwe miejsce kopca. Należy jednak zachować kolejność: od ostatniego elementu, który nie jest liściem (czyli rodzica ostatniego elementu tablicy), aż do korzenia.  Ta metoda działa w czasie O(N).

# Sortowanie zostanie wykonane przez 'rozebranie' kopca, czyli usuniecie z niego wszystkich elementów. W zasadzie już mamy kod, który to realizuje - usuwając korzeń przemieszczamy go na ostatnią pozycję w kopcu (a ostatni element jest przemieszczany w jego miejsce). Jednakże osoby, które fizycznie usuwały z tablicy ostatni element (np. metodą pop) muszą teraz przerobić swój program - należy  tak zmodyfikować metodę dequeue, żeby nie usuwała ostatniego elementu, a rozmiar kopca nie może zależeć od rozmiaru tablicy (musi być 'ręcznie' zwiększany  w enqueue i zmniejszany w dequeue).
# Bez fizycznego usuwania  po 'rozebraniu'  kopca dostaniemy posortowaną tablicę (jeżeli kopiec był kopcem maksymalnym to uzyskamy tablicę posortowaną rosnąco - na końcu wyląduje element największy, potem coraz mniejsze). 

# W main-ie wykonaj 2 osobne testy. Niech main zacznie się od wczytania numeru testu i w zależności od wpisanej wartości (1 lub 2) wykona się zadany test.

# TEST 1: 
# Niech dana będzie lista z danymi:
#  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
# Stwórz na jej podstawie listę (tablicę), której elementy są obiektami utworzonej na poprzednich zajęciach klasy.
# Przykładowo może to być instrukcja:
# [ Elem(key, value) for key,value in  [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]]
# Przekaż tak utworzoną tablicę jako parametr konstruktora przy tworzeniu kopca.
# Wypisz utworzony kopiec jako tablicę i jako drzewo 2D, a następnie, po rozebraniu kopca, wypisz posortowaną tablicę (tą którą kopiec dostał jako argument przy jego tworzeniu). 
# Zaobserwuj i wypisz, czy sortowanie jest stabilne, tzn. czy kolejność elementów o tym samym priorytecie zostanie zachowana (w porównaniu z ich kolejnością w liście z danymi). Wypisane powinno zostać jedno słowo:
# STABILNE lub NIESTABILNE


# 2. Drugim algorytmem do zrealizowania jest sortowanie przez wybieranie.
 
#  Napisz dwie metody sortujące pythonową listę algorytmem przez wybieranie: jedną, wykorzystującą zamianę miejscami elementów (swap), i drugą, wykorzystującą przesunięcie elementów (shift). W tym drugim wypadku shift można osiągnąć przez pop i insert.


# Analogicznie jak w poprzednim punkcie z listy krotek: [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')] stwórz  tablicę elementów, posortuj ją wariantem 'swap', wypisz postortowaną tablicę.   Zaobserwuj i wypisz, czy sortowanie jest stabilne. Wypisane powinno zostać jedno słowo:
# STABILNE lub NIESTABILNE
# Stwórz ponownie tablicę elementów (gdyż poprzednia jest już posortowana), posortuj ją wariantem 'shift', wypisz postortowaną tablicę.   Zaobserwuj i wypisz, czy sortowanie jest stabilne. Wypisane powinno zostać jedno słowo:
# STABILNE lub NIESTABILNE


# TEST 2: 
# Wygeneruj losowo 10000 liczb w przedziale od 0 do 99 i wpisz je do tablicy. 
# Posortuj tę tablicę przez stworzenie i rozebranie kopca. Wypisz czas sortowania takiej tablicy (uwzględniający czas stworzenia kopca z tablicy). W celu realizacji tego zadania  należy zaimportować moduły random i time.  Do generowania liczb można wykorzystać zapis int(random.random() * 100) powodujący wylosowanie liczby całkowitej z zakresu 0-99, natomiast do pomiaru czasu można zaadaptować kod:

# t_start = time.perf_counter()
# # testowana metoda
# t_stop = time.perf_counter()
# print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start))

# Powtórz sortowanie dla metody przez wybieranie w waruancie 'swap' i 'shift'. Wypisz czasy obu sortowań.

# UWAGA - dla każdego sortowania potrzebna jest osobna kopia tablicy, gdyż są to sortowania 'in situ' i po każdym tablica jest postortowana.


class elem:
    def __init__(self, priorytet, dane):
        self.__priorytet = priorytet
        self.__dane = dane

    def __lt__(self, other):
        return self.__priorytet < other.__priorytet
    def __gt__(self, other):
        return self.__priorytet > other.__priorytet
    
    def __repr__(self):
        return f"{self.__priorytet} : {self.__dane}"
    

class kopiec:
    def __init__(self, tab2sort = None):
        if tab2sort is None:
            self.tab = []
            self.heap_size = 0
        else:
            self.tab = tab2sort
            self.heap_size = len(tab2sort)
            for i in range(self.heap_size // 2, -1, -1):
                self.elem_down_check(i)
            # for i in range(self.heap_size):
            #     self.dequeue()
            # self.heap_size = len(tab2sort)
           
    
    def is_empty(self):
        return self.tab == []

    def peek(self):
        if self.is_empty():
            return None
        return self.tab[0]
    
    def left(self, idx):
        return 2 * idx + 1
    
    def right(self, idx):
        return 2 * idx + 2
    
    def parent(self, idx):
        return (idx - 1) // 2

    def dequeue(self):
        if self.is_empty():
            return None
        self.heap_size -= 1
        root = self.tab[0][0]
        self.tab[0], self.tab[self.heap_size] = self.tab[self.heap_size], self.tab[0]
        self.elem_down_check(0)
        return root
    
    def elem_down_check(self, idx):
        left_idx = self.left(idx)
        right_idx = self.right(idx)
        if left_idx < self.heap_size and right_idx < self.heap_size:
            if self.tab[left_idx] > self.tab[right_idx]:
                if self.tab[left_idx][0] > self.tab[idx][0]:
                    self.tab[idx], self.tab[left_idx] = self.tab[left_idx], self.tab[idx]
                    return self.elem_down_check(left_idx)
            else:
                if self.tab[right_idx][0] > self.tab[idx][0]:
                    self.tab[idx], self.tab[right_idx] = self.tab[right_idx], self.tab[idx]
                    return self.elem_down_check(right_idx)
        if left_idx < self.heap_size:
            if self.tab[left_idx] > self.tab[idx]:
                self.tab[idx], self.tab[left_idx] = self.tab[left_idx], self.tab[idx]
                return self.elem_down_check(left_idx)
        elif right_idx < self.heap_size:
            if self.tab[right_idx] > self.tab[idx]:
                self.tab[idx], self.tab[right_idx] = self.tab[right_idx], self.tab[idx]
                return self.elem_down_check(right_idx)
        
    def enqueue(self, element : elem):
        if self.heap_size == len(self.tab):
            self.tab.append(element)
        else:
            self.tab[self.heap_size] = element
        self.heap_size += 1
        self.elem_up_check(self.heap_size - 1)

    def elem_up_check(self, idx):
        if idx == 0:
            return
        parent_idx = self.parent(idx)
        if self.tab[parent_idx] < self.tab[idx]:
            self.tab[parent_idx], self.tab[idx] = self.tab[idx], self.tab[parent_idx]
            return self.elem_up_check(parent_idx)

    def print_tab(self):
        print ('{', end=' ')
        print(*self.tab[:self.heap_size], sep=', ', end = ' ')
        print( '}')

    def print_tree(self, idx = 0, lvl = 0):
        if idx<self.heap_size:           
            self.print_tree(self.right(idx), lvl+1)
            print(2*lvl*'  ', self.tab[idx] if self.tab[idx] else None)           
            self.print_tree(self.left(idx), lvl+1)


def swap(tab2sort):
    for i in range(len(tab2sort)):
        idx = i  
        for j in range(i+1, len(tab2sort)):
            if tab2sort[j][0] < tab2sort[idx][0]:
                idx = j
        tab2sort[idx], tab2sort[i] = tab2sort[i], tab2sort[idx]
    return tab2sort

def shift(tab2sort):
    for i in range(len(tab2sort)):
        idx = i
        for j in range(i+1, len(tab2sort)):
            if tab2sort[j] < tab2sort[idx]:
                idx = j
        tab2sort.insert(i, tab2sort.pop(idx))
    return tab2sort


def wybieranie(tab2sort, var = 'swap'):
    if var == 'swap':
        return swap(tab2sort)
    else:
        return shift(tab2sort)