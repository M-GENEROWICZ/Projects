from aplikacja_testowa import *

def fitting(P, T):
    Parents = string_compare_PD(wzorzec, tekst)[1]
    max_glob = None
    idx_glob = None
    for k in range(1, len(Parents[0])-1):
        i = len(Parents)-1
        letter = Parents[i][k]
        max = 0
        idx = None
        num = 0
        while letter != 'X':
            if num >= max:
                idx = k+1
                max = num
            if letter == 'S':
                i -= 1
                k -= 1
                num = 0
            elif letter == 'M':
                k -= 1
                i -= 1
                num += 1
            elif letter == 'I':
                num = 0
                k -= 1
            else:
                num = 0
                i -= 1
            letter = Parents[i][k]
        if num >= max:
                idx_glob = k
                max_glob = num
        elif max > max_glob:
            idx_glob = idx
            max_glob = max
    return idx_glob

wzorzec = ' bin' #P
tekst = ' mokeyssbanana' #T
# print(string_compare_PD(wzorzec, tekst))
# print(string_compare(wzorzec, tekst))
# Parents = string_compare_PD(wzorzec, tekst)[1]
# print(reverse_path(Parents))
print(fitting(wzorzec, tekst))