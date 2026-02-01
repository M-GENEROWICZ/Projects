# 1. Drzewa sufiksowe

# Jednym ze sposobów bardzo szybkiego wyszukiwania wzorców w tekście jest wykorzystanie drzewa sufiksowego. Otrzymujemy je poprzez odpowiednie przekształcenie tekstu, w którym ma się odbywać poszukiwanie. Można wtedy znaleźć w tym tekście dowolny wzorzec w czasie proporcjonalnym do jego długości, co jest zwykle bardzo szybkie. Przetwarzanie tekstu może natomiast zająć więcej czasu.

# Drzewo sufiksowe to skompresowane drzewo Trie dla wszystkich sufiksów występujących w tekście. Aby zbudować drzewo sufiksowe, należy najpierw wygenerować sufiksy dla całego tekstu. Następnie otrzymane sufiksy potraktować jako oddzielne słowa i zbudować dla nich skompresowane drzewo Trie, tzn. takie, że połączone są fragmenty, w których węzły mają tylko jednego potomka. W ogólności można najpierw zbudować zwykłe drzewo Trie, a dopiero potem je skompresować. Przykładowo, mając tekst “banana\0”, otrzymujemy sufiksy:

# banana\0
# anana\0
# nana\0
# ana\0
# na\0
# a\0
# \0

# Zwykłe drzewo Trie przyjmuje wtedy postać: (źródło: geeksforgeeks.org)

# A skompresowane:

# Wyszukiwanie wzorców w drzewie sufiksowym odbywa się w dość prosty sposób. Należy wybrać pierwszy znak wzorca i korzeń utworzonego drzewa. Następnie, dla każdego znaku we wzorcu, jeżeli istnieje odpowiednia krawędź z wybranego węzła, to przejść nią do kolejnego węzła. Jeżeli na pewnym etapie nie będzie krawędzi, to nie ma wzorca w tekście. Natomiast jeżeli uda się przetworzyć wszystkie znaki z wzorca, to znaczy, że został znaleziony. Przykładowe poszukiwanie „nan”:

# Łatwo można także wyznaczyć liczbę wystąpień danego podciągu - wystarczy policzyć liście poddrzewa osiągniętego przez przejście przez kolejne znaki z wzorca. Przykładowo „na” - 2 liście, 2 wystąpienia w tekście.

# Wybierz dowolny ciąg (może być „banana\0”), zbuduj i wyświetl dla niego drzewo sufiksowe. Do wyświetlania drzewa możesz wykorzystać kod z jednego z poprzednich ćwiczeń. Następnie wybierz kilka wzorców (istniejących i nieistniejących w tekście), wyszukaj je w drzewie i policz wystąpienia.

# Określenie pozycji w tekście, na której znajduje się szukany wzorzec, jest zadaniem nieco trudniejszym. Wymaga ono wprowadzenia pewnych modyfikacji w drzewie, informujących o początkowym indeksie każdego podciągu i jego długości. W ramach laboratorium zadanie to nie będzie realizowane.


# 2. Tablice sufiksowe

# Tablica sufiksowa to posortowana tablica wszystkich sufiksów danego ciągu. Przewaga tablic nad drzewami sprowadza się do łatwiejszej konstrukcji w czasie O(n) i mniejszych wymagań pamięciowych. 

# Metoda naiwna budowy tablicy sufiksowej: wyznacz wszystkie sufiksy ciągu i oznacz je indeksami, wpisz do tablicy, a następnie posortuj w kolejności alfabetycznej. Tablicę sufiksową stanowią indeksy kolejnych sufiksów po posortowaniu.

# Przykład dla „banana\0”:

# 0 banana\0                                6 \0
# 1 anana\0     Posortuj sufiksy    5 a\0
# 2 nana\0      ---------------->    3 ana\0
# 3 ana\0        alfabetycznie        1 anana\0
# 4 na\0                                        0 banana\0
# 5 a\0                                          4 na\0  
# 6 \0                                            2 nana\0

# Tablica sufiksowa dla "banana\0" to {6, 5, 3, 1, 0, 4, 2}. 

# Następnie można zastosować przeszukiwanie binarne do znalezienia wybranego wzorca, przechodząc za każdym razem do prawej lub lewej połowy tablicy, w zależności od kolejności alfabetycznej między sufiksami a poszukiwanym wzorcem.

# Skonstruuj tablicę sufiksową dla wybranego ciągu (może być „banana\0”) i wyszukaj przykładowy wzorzec.

# Taką tablicę można również skonstruować z drzewa sufiksowego poprzez przejście po nim DFS w kolejności alfabetycznej. Indeksy 0...N-1 w tablicy odpowiadają liściom w kolejności odwiedzenia. Natomiast wartości przechowywane w tych liściach (a zatem i w elementach tablicy) to indeksy kolejnych sufiksów od 0 (dla całego tekstu, np. banana\0) do N-1 (dla ostatniego znaku, np. \0) - jak w przykładzie powyżej.

# Z otrzymanego wcześniej drzewa sufiksowego zbuduj tablicę sufiksową, wyświetl ją i wyszukaj przykładowy wzorzec.


