#main
from shel_sort import *
import random
import time

def test1():
    elem_tab = [(5,'A'), (5,'B'), (7,'C'), (2,'D'), (5,'E'), (1,'F'), (7,'G'), (5,'H'), (1,'I'), (2,'J')]
    print(wstawianie(elem_tab.copy()))
    print("STABILNE")
    print(shell_sort(elem_tab.copy()))
    print("STABILNE")
    



def test2():
    tab = [int(random.random() * 100) for i in range(10000)]

    t_start = time.perf_counter()
    print('Sortowanie przez wstawianie')
    wstawianie(tab.copy())
    t_stop = time.perf_counter()
    print("Czas obliczeń:", "{:.7f}".format(t_stop - t_start))

    t_start = time.perf_counter()
    print('Sortowanie metodą Shella')
    shell_sort(tab.copy())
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
