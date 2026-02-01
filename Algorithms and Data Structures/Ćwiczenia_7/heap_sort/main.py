#main
from heap_sort import *
import random
import time

def test1():
    elem_tab = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    print(wybieranie(elem_tab.copy(), 'swap'))
    print("NIESTABILNE")
    print(wybieranie(elem_tab.copy(), 'shift'))
    print("STABILNE")
    print('Kopiec')
    heap = kopiec(elem_tab)
    heap.print_tab()
    heap.print_tree()
    while heap.heap_size > 0:
        heap.dequeue()
    heap.heap_size = len(elem_tab)
    print('Sortowanie kopcem')
    heap.print_tab()
    print("NIESTABILNE")



def test2():
    tab = [int(random.random() * 100) for i in range(10000)]
    t_start = time.perf_counter()
    tab_heap = [elem(key, None) for key in tab]
    heap = kopiec(tab)
    while heap.heap_size > 0:
        heap.dequeue()
    heap.heap_size = len(tab)
    print('Sortowanie kopcem')
    t_stop = time.perf_counter()
    print("Czas obliczeń dla kopca:", "{:.7f}".format(t_stop - t_start))

    t_start = time.perf_counter()
    print('Sortowanie przez wybieranie z metodą swap')
    wybieranie(tab.copy(), 'swap')
    t_stop = time.perf_counter()
    print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start))

    t_start = time.perf_counter()
    print('Sortowanie przez wybieranie z metodą shift')
    wybieranie(tab.copy(), 'shift')
    t_stop = time.perf_counter()
    print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start))
    


def main():
    nr_test = input()
    if nr_test == '1':
        test1()
    elif nr_test == '2':
        test2()
    else:
        print("Nie ma takiego testu")
        return
    
if __name__ == "__main__":
    main()

