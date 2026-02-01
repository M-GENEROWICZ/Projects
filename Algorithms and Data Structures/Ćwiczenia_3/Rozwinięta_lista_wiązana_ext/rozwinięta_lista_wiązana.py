#Zaimplementuj  rozwiniętą listę wiązaną (ang. unrolled linked list).  Zdefiniuj klasę reprezentującą element takiej listy - powinien on zawierać 'stałą' tablicę (stworzoną analogicznie jak w poprzednim zadaniu - jej rozmiar może być pamiętany w zmiennej globalnej), jej aktualne wypełnienie (czyli liczbę aktualnie znajdujących się w niej elementów) oraz wskazanie na następny element listy. Dodatkowo przydatne będą metody wstawiająca i usuwająca w miejscu wskazanym przez indeks (z przesunięciem pozostałych elementów).

# Następnie należy zaimplementować klasę reprezentującą listę, zawierającą metody:
# konstruktor tworzący pustą listę
# get - pobierająca daną spod podanego indeksu
# insert - wstawiająca daną w miejscu wskazanym przez podany indeks, przesuwając istniejące elementy w prawo;  jeżeli tablica elementu w którym ma nastąpić wstawienie jest pełna to do listy dokładany jest nowy element, połowa zapełnionej tablicy jest przenoszona do nowego elementu i wstawienie danej zachodzi albo w opróżnianym elemencie albo we wstawianym (w zależności gdzie 'wypada' miejsce wskazane przez indeks). Podanie indeksu większego od aktualnej liczby elementów listy skutkuje wstawieniem danej na końcu listy.
# delete - usuwająca  daną spod podanego indeksu - dodatkowo jeżeli tablica jest zapełniona mniej niż w połowie z następnego elementu listy jest do niej przenoszone tyle elementów, aby przekroczyć połowę; jeżeli to przeniesienie spowoduje, że zapełnienie tablicy w tym następnym elemencie spadnie poniżej połowy wtedy wszystkie je elementy są przenoszone do tablicy we wcześniejszym elemencie listy (tej, z której usuwana była dana), a element listy z pustą już tablicą jest usuwany.
# W celach testowych przydatna będzie funkcja/metoda wypisująca całą listę.
# UWAGA: Indeks o którym mowa w insert i delete dotyczy całej listy (czyli jest to numer elementu w liście a nie w którejś z tablic w elementach listy)
 
# Sprawdź działanie zaimplementowanej listy:
# niech zmienna reprezentująca rozmiar tablicy ma wartość 6
# utwórz pustą listę
# wywołaj w pętli metodę insert do wpisana do listy kolejno 9-ciu danych (kolejnych liczb od 1 do 9)
# użyj get do wypisania elementu listy o indeksie 4  (numeracja od 0)
# użyj insert do wstawienia do listy kolejnych 2-ch danych (10 i 11) pod indeksy: 1 i 8
# wypisz aktualny stan listy
# użyj delete do usunięcia z listy  danych spod indeksów 1 i 2
# wypisz aktualny stan listy

class elem:
    def __init__(self, size):
        self.lst = [None] * size
        self.next = None
    
    def not_None(self):
        return sum(x is not None for x in self.lst)
    


class unrolled:
    def __init__(self, size = 4):
        self.head = None
        self.size = size

    def div_conq(self, tab):
        tab.next = elem(self.size)
        length = self.size
        mid = (length+1)//2
        tab.next.lst[:mid] = tab.lst[mid:]+ [None] * (length % 2)
        tab.lst[mid:] = [None] * (length - mid)

    def get(self, idx):
        tab = self.head
        while idx >= self.size:
            if tab.next is None:
                return IndexError
            idx -= tab.not_None()
            tab = tab.next
        if tab.lst[idx] is None:
            idx -= tab.not_None()
            if tab.next is None:
                return IndexError
            tab = tab.next
        return tab.lst[idx]
    
    def insert(self, idx, val):
        if self.head is None:
            self.head = elem(self.size)
            self.head.lst[0] = val
            return
        data = self.head
        i = self.size
        while i < idx and data.next is not None:
            idx -= data.not_None()
            data = data.next
        if data.next is None and data.not_None() == self.size:
            self.div_conq(data)
            data = data.next
            idx -= self.size//2
        elif data.next is None and data.not_None() == self.size:
               idx -= data.not_None()
        if data.lst[idx] is None and data.lst[idx - 1] is None:
            idx = self.size - data.not_None()
            data.lst[idx] = val
        elif data.lst[idx] is None:
            data.lst[idx] = val
        else:
            data.lst = data.lst[:idx] + [val] + data.lst[idx:-1]
        
    def delete(self, idx):
        data = self.head
        while idx >= self.size:
            if data.next is None:
                return IndexError
            idx -= data.not_None()
            data = data.next
        if data.lst[idx] is None:
            return IndexError
        data.lst = data.lst[:idx] + data.lst[idx+1:] + [None]
        if data.not_None() < self.size//2:
            if data.next is not None:
                miss = data.not_None() - self.size//2
                data.lst = data.lst + data.next.lst[:miss]
                data.next.lst = data.next.lst[miss:] + [None] * miss
                if data.next.not_None() < self.size//2:
                    data.lst = data.lst + data.next.lst + [None] * (data.not_None() - data.next.not_None())
                    if data.next.next is not None:
                        data.next = data.next.next
                    else:
                        data.next = None
            
                
    def print_list(self):
        current = self.head
        while current:
            current_txt = '--> \t[' + '=> '.join([str(x) for x in current.lst if x is not None]) + ']'
            print(current_txt)
            current = current.next
        print('\n\n')
