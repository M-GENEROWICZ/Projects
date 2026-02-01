#main
from tab_cykl import *

tab = cyclic_tab()

for i in range(1, 5):
    tab.enqueue(i)

print(tab.dequeue())

print(tab.peek())

print(tab)

for i in range(5, 9):
    tab.enqueue(i)

tab.print_tab()

while not tab.is_empty():
    print(tab.dequeue())

print(tab)