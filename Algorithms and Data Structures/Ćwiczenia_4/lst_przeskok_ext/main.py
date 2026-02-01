#main
from lst_przeskok import *

random.seed(42)
lista = skip_list_elem(6)

for i in range(1,16):
    lista.insert(i, chr(64+i))
lista.displayList_()

print('Wartość dla klucza = 2 wynosi ', lista.search(2))
lista.insert(2, 'Z')
print('Wartość dla klucza = 2 wynosi ', lista.search(2))
lista.remove(5)
lista.remove(6)
lista.remove(7)
print(lista)
lista.insert(6, 'W')
print(lista)