#main
from lista_dwukierunkowa import *

lista_uczelni = [('AGH', 'Kraków', 1919),
            ('UJ', 'Kraków', 1364),
            ('PW', 'Warszawa', 1915),
            ('UW', 'Warszawa', 1915),
            ('UP', 'Poznań', 1919),
            ('PG', 'Gdańsk', 1945)]

uczelnie = linked_list()
for i in lista_uczelni[:3]:
    uczelnie.append(i)

for i in lista_uczelni[3:]:
    uczelnie.add(i)

print(uczelnie)
print(uczelnie.back())

print(uczelnie.length())

uczelnie.remove()

print(uczelnie.get())

uczelnie.remove_end()

print(uczelnie)
print(uczelnie.back())

uczelnie.destroy()

print(uczelnie.is_empty())

uczelnie.remove()

uczelnie.remove_end()

uczelnie.append(lista_uczelni[0])

uczelnie.remove_end()

print(uczelnie.is_empty())
