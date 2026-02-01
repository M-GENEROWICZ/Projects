from macierze import *


# W main-ie sprawdź działanie zaimplementowanej klasy przez stworzenie macierzy:
# | 1   0   2 |
# |-1   3   1 |

#  i wyświetlenie wyników następujących operacji:
# - transpozycja tej macierzy,
# - suma tej macierzy  z macierzą:
# | 1   1   1 |
# | 1   1   1 |
# utworzoną przez podanie rozmiarów macierzy (czyli drugim 'konstruktorem')
# - mnożenie tej macierzy przez macierz:
# | 3   1 |
# | 2   1 |
# | 1   0 |

# Proszę, aby w finalnej wersji programu nie wyświetlać nic poza powyższymi trzema macierzami wynikowymi (żadnych dodatkowych opisów ani komentarzy).

m1 = Matrix([
    [1, 0, 2],
    [-1, 3, 1]])

m2 = Matrix((2, 3), 1)

m3 = Matrix([
    [3, 1],
    [2, 1],
    [1, 0]])

print(transpose(m1))
print(m1+m2)
print(m1*m3)
