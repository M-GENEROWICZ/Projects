#shell sort
# Sortowanie metodą Shella to w pewnym sensie uogólniona metoda sortowania przez wstawianie (ang. insertion sort). W wersji "zwykłej" elementy przesuwane są o 1 pozycję aż trafią na odpowiednie miejsce.
# W metodzie Shella możliwe jest przesuwanie elementów położonych dalej od siebie, co zmniejsza liczbę operacji i zwiększa efektywność działania. Zamiast przesuwania elementów lepiej może się sprawdzić swapowanie. Zamiast sprawdzania i przesuwania o 1 element poruszamy się co h elementów. Taka operacja powinna być powtórzona h razy (czyli startujemy po kolei z pierwszych h elementów, rozpatrując za każdym razem co h-ty element). Po wykonaniu wszystkich h przebiegów wartość h jest zmniejszana i cały proces powtarzany, aż do momentu, gdy h osiągnie wartość 1 (to będzie ostatnie powtórzenie).

# Istotnym czynnikiem, świadczącym o efektywności metody Shella, jest dobór odpowiednich odstępów h. Niestety, znalezienie optymalnych wartości jest bardzo trudnym zadaniem. W pierwotnej propozycji shella h zaczynało od wartości N//2 i było zmniejszane również dwukrotnie - zacznij od tej implementacji.

# Lepszym wyborem początkowej wartości h może być największa wartość (3k-1)/2, mniejsza od N/3, gdzie N to liczba elementów w zbiorze. Mniejsze odstępy h otrzymujemy poprzez całkowitoliczbowe dzielenie poprzedniej wartości h przez 3.

# Zaimplementuj 'zwykłe' sortowanie przez wstawianie oraz metodę Shella.

# Dla listy: [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')] sprawdź działanie obu metod sortowania przez wstawianie i porównaj wyniki (stwórz z listy tablicę elementów jak w poprzednim zadaniu). Zaobserwuj i wypisz stabilność obu wersji algorytmu sortującego.

# Wygeneruj 10000 losowych elementów (o wartościach od 0 do 99), którymi wypełnisz wejściową tablicę. Posortuj ją obiema metodami i porównaj  czas ich wykonania Porównaj także ten czas  z czasem wykonania sortowania kopcowego z poprzedniego ćwiczenia.

# UWAGA - dla każdego sortowania potrzebna jest osobna kopia tablicy, gdyż są to sortowania 'in situ'!

def wstawianie(tab2sort):
    N = len(tab2sort)
    for i in range(1, N):
        for j in range(i, 0, -1):
            if tab2sort[j] < tab2sort[j-1]:
                tab2sort[j], tab2sort[j-1] = tab2sort[j-1], tab2sort[j]
            else:
                break
    return tab2sort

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