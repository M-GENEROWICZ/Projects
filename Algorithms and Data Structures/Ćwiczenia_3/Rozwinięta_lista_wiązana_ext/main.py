#main
from rozwinięta_lista_wiązana import *

size = 6
urll = unrolled(size)
# urll.insert(0, 0)

# urll.print_list()


for i in range(1,10):
    urll.insert(i-1, i)
    urll.print_list()
    print()

print(urll.get(4))

urll.insert(1, 10)
urll.insert(8, 11)
urll.print_list()

urll.delete(1)
urll.delete(2)
urll.print_list()

# urll.insert(1, 10)
# urll.print_list()
# # urll.print_list()