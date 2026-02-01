#Celem ćwiczenia jest wykorzystanie realokowalnej tablicy cyklicznej  jako 'bazy' do stworzenia kolejki.
# Nie można wykorzystać wprost listy pythonowej, gdyż ona nie obsługuje 'cykliczności'. Dlatego zaimplementujemy tablicę cykliczną jako pythonową listę o zadanym rozmiarze np:
# tab = [None for i in range(size)]
# i sami będziemy realizować zmianę tego rozmiaru - kiedy braknie pamięci należy stworzyć tablicę dwukrotnie większą i odpowiednio poprzemieszczać w niej dotychczasowe dane. UWAGA - brak pamięci wystąpi tylko wtedy, gdy indeks miejsca zapisu 'dogoni' indeks miejsca odczytu.

# Zdefiniuj klasę reprezentującą kolejkę.  Reprezentacja kolejki powinna zawierać pola przechowujące:  realokowalną tablicę (jak opisano powyżej), jej aktualny rozmiar, indeks miejsca zapisu do kolejki i indeks miejsca odczytu z kolejki.
# Następnie należy zaimplementować metody:
# konstruktor tworzący pustą kolejkę - ALE pusta nie znaczy, że tablica ma być pusta - w sensie równa None. Ma powstać  5-cio elementowa tablica  (na razie niczym niewypełniona), rozmiar będzie ustawiony na 5 a oba indeksy na 0.
# is_empty - zwracająca True jeżeli indeks miejsca odczytu jest równy indeksowi miejsca zapisu
# peek - zwracająca daną z miejsca odczytu lub None dla pustej kolejki
# dequeue - usuwa z początku kolejki (miejsca odczytu), zwraca None jeżeli kolejka jest pusta lub daną z miejsca odczytu (wtedy przed zwróceniem danej przesuwa się indeks miejsca odczytu o 1 z uwzględnieniem ewentualnego zapętlenia na końcu tablicy).
# enqueue - otrzymująca dane do wstawienia na koniec kolejki kolejki, po wstawieniu której należy przesunąć indeks miejsca zapisu o 1 z uwzględnieniem ewentualnego zapętlenia na końcu tablicy. Jeżeli po przesunięciu oba indeksy są takie same należy dwukrotnie powiększyć tablicę przez realokację oraz odpowiednio rozsunąć dane - wszystko od od miejsca 'spotkania' indeksów do 'starego' końca tablicy musi być przemieszczone na koniec powiększonej tablicy. Należy pamiętać o odpowiednim uaktualnieniu rozmiaru tablicy oraz indeksu miejsca odczytu.
# __str__ do wypisywania printem obiektu stworzonej klasy - czyli kolejki - jako ciąg jako wartości od początku kolejki do jej końca zapisany w nawiasach [ ] (tak jak lista pythonowa).
# W celach testowych przydatna  też będzie metoda  wypisująca stan tablicy (czyli listę pythonową w której jest zaimplementowana kolejka).
 
# W main-ie sprawdź działanie zaimplementowanej kolejki przez:
# utworzenie pustej kolejki
# użycie enqueue do wpisana do niej  4 danych - kolejnych liczb od 1 do 4,
# użycie dequeue do odczytu pierwszej wpisanej danej i wypisanie jej
# użycie  peek do odczytu drugiej  wpisanej danej i wypisanie jej
# testowe wypisanie aktualnego stanu kolejki (wpisanych danych od początku kolejki (indeks odczytu) do jej końca (indeks zapisu))
# użycie enqueue do wpisana do kolejki następnych 4 danych - kolejnych liczb od 5 do 8,
# testowe wypisanie aktualnego stanu tablicy (czyli wewnętrznej reprezentacji)
# opróżnienie kolejki z wypisaniem usuwanych danych (użycie dequeue w pętli dopóki w kolejce będą dane)
# wypisanie kolejki (powinna być pusta)

class cyclic_tab:
    def __init__(self):
        self.size = 5
        self.tab = [None for i in range(self.size)]
        self.write = 0
        self.read = 0


    def is_empty(self):
        return self.read == self.write
    
    def peek(self):
        if self.is_empty():
            return None
        return self.tab[self.read]
    
    def dequeue(self):
        if self.is_empty():
            return None
        data = self.tab[self.read]
        self.read = (self.read + 1) % self.size
        return data
    
    def enqueue(self, data):
        self.tab[self.write] = data
        self.write = (self.write + 1) % self.size
        if self.write == self.read:
            new_tab = [*self.tab[:self.write], *[None for i in range(self.size)], *self.tab[self.write:]]
            self.read = self.write +self.size
            self.size *= 2
            self.tab = new_tab
           

    def __str__(self):
        if self.is_empty():
            return '[]'
        txt = '['
        for i in range(self.read, self.write+self.size):
            txt += str(self.tab[i % self.size]) + ', '
            if i % self.size == self.write - 1:
                break
        return txt[:-2] + ']'
    

    def print_tab(self):
        print(str(self.tab))