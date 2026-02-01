#main
from Bdrzewo import *


Bdrzewo1 = Btree(4)
elements = [5, 17, 2, 14, 7, 4, 12, 1, 16, 8, 11, 9, 6, 13, 0, 3, 18, 15, 10, 19]
for i in elements:
    Bdrzewo1.insert(i)
    Bdrzewo1.print_tree()

#5 poziomów
Bdrzewo2 = Btree(4)
for i in range(200):
    Bdrzewo2.insert(i)
    if i == 19:
        Bdrzewo2.print_tree()
Bdrzewo2.print_tree()

#4 poziomy
Bdrzewo3 = Btree(6)
for i in range(200):
    Bdrzewo3.insert(i)
Bdrzewo3.print_tree()

