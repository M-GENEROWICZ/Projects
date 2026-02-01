#main
from kopiec import *

heap = kopiec()
priorytety = [7, 5, 1, 2, 5, 3, 4, 8, 9]
hasło = "GRYMOTYLA"
for i in range(len(priorytety)):
    element = elem(priorytety[i], hasło[i])
    heap.enqueue(element)
heap.print_tree()
heap.print_tab()
first = heap.dequeue()
heap.print_tab()
print(heap.peek())
heap.print_tab()
print(first)
while heap.heap_size > 0:
    print(heap.dequeue())
    print()
heap.print_tab()
