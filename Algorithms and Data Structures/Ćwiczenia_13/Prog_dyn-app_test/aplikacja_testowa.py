def string_compare(P, T, i = None, j = None) -> int:
    if i == None:
        i = len(P)-1
    if j == None:
        j = len(T)-1
    if (i == 0 ): return j
    if (j == 0 ): return i
    zamian    = string_compare(P,T,i-1,j-1) + (P[i]!=T[j])
    wstawień = string_compare(P,T,i,j-1) + 1
    usunięć   = string_compare(P,T,i-1,j) + 1
 
    najniższy_koszt = min(zamian, wstawień, usunięć)
    return najniższy_koszt


def string_compare_PD(P, T):
    D = [['\\']+[T[x] for x in range(len(T))],
         [0]+[x for x in range(len(T))],
         *[[0 for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        D[i+1][0] = P[i]
        D[i+1][1] = i

    Parents = [['\\']+[T[x] for x in range(len(T))],
         ['I' for x in range(len(T)+1)],
         *[['X' for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        Parents[i+1][0] = P[i]
        Parents[i+1][1] = 'D'
    Parents[1][1] = 'X'

    for i in range(2,len(D)):
        for j in range(2,len(D[0])):
            zamiana = D[i-1][j-1] + (P[i-1]!=T[j-1])
            wstawianie = D[i][j-1] + 1
            usunięcie = D[i-1][j] + 1
            D[i][j] = min(zamiana, wstawianie, usunięcie)
            if D[i][j] == zamiana:
                Parents[i][j] = 'S' if P[i-1]!=T[j-1] else 'M'
            elif D[i][j] == wstawianie:
                Parents[i][j] = 'I'
            else:
                Parents[i][j] = 'D'
    return D[-1][-1], Parents, D


def string_compare_PD2(P, T):
    D = [['\\']+[T[x] for x in range(len(T))],
         [0] * (len(T)+1),
         *[[0 for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        D[i+1][0] = P[i]
        D[i+1][1] = i

    Parents = [['\\']+[T[x] for x in range(len(T))],
         ['X'] * (len(T)+1),
         *[['X' for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        Parents[i+1][0] = P[i]
        Parents[i+1][1] = 'D'
    Parents[1][1] = 'X'

    for i in range(2,len(D)):
        for j in range(2,len(D[0])):
            zamiana = D[i-1][j-1] + (P[i-1]!=T[j-1])
            wstawianie = D[i][j-1] + 1
            usunięcie = D[i-1][j] + 1
            D[i][j] = min(zamiana, wstawianie, usunięcie)
            if D[i][j] == zamiana:
                Parents[i][j] = 'S' if P[i-1]!=T[j-1] else 'M'
            elif D[i][j] == wstawianie:
                Parents[i][j] = 'I'
            else:
                Parents[i][j] = 'D'
    return Parents, D


def reverse_path(Parents):
    path = []
    j = len(Parents[0])-1
    i = len(Parents)-1
    letter = Parents[i][j]
    while letter != 'X':
        path.append(letter)
        if letter == 'S' or letter == 'M':
            j -= 1
            i -= 1
        elif letter == 'I':
            j -= 1
        else:
            i -= 1
        letter = Parents[i][j]
    return ''.join(path[::-1])


def fitting(P, T):
    D = [['\\']+[T[x] for x in range(len(T))],
         [0] * (len(T)+1),
         *[[0 for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        D[i+1][0] = P[i]
        D[i+1][1] = i

    Parents = [['\\']+[T[x] for x in range(len(T))],
         ['X'] * (len(T)+1),
         *[['X' for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        Parents[i+1][0] = P[i]
        Parents[i+1][1] = 'D'
    Parents[1][1] = 'X'

    for i in range(2,len(D)):
        for j in range(2,len(D[0])):
            zamiana = D[i-1][j-1] + (P[i-1]!=T[j-1])
            wstawianie = D[i][j-1] + 1
            usunięcie = D[i-1][j] + 1
            D[i][j] = min(zamiana, wstawianie, usunięcie)
            if D[i][j] == zamiana:
                Parents[i][j] = 'S' if P[i-1]!=T[j-1] else 'M'
            elif D[i][j] == wstawianie:
                Parents[i][j] = 'I'
            else:
                Parents[i][j] = 'D'

    
    idx = len(Parents[-1]) - 1
    for i in range(len(D[-1]) - 1, 0, -1):
        if D[-1][i] < D[-1][idx]:
            idx = i
            if i == 0:
                break
    end = idx
    x = len(Parents) - 1
    letter = Parents[x][idx]
    while letter != 'X':
        if letter == 'S' or letter == 'M':
            idx -= 1
            x -= 1
        elif letter == 'I':
            idx -= 1
        else:
            x -= 1
        letter = Parents[x][idx]
    return idx, end


def common_seq(P, T):
    D = [['\\']+[T[x] for x in range(len(T))],
         [0]+[x for x in range(len(T))],
         *[[0 for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        D[i+1][0] = P[i]
        D[i+1][1] = i

    Parents = [['\\']+[T[x] for x in range(len(T))],
         ['I' for x in range(len(T)+1)],
         *[['X' for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        Parents[i+1][0] = P[i]
        Parents[i+1][1] = 'D'
    Parents[1][1] = 'X'

    for i in range(2,len(D)):
        for j in range(2,len(D[0])):
            zamiana = D[i-1][j-1] + (P[i-1]!=T[j-1]) * 1000
            wstawianie = D[i][j-1] + 1
            usunięcie = D[i-1][j] + 1
            D[i][j] = min(zamiana, wstawianie, usunięcie)
            if D[i][j] == zamiana:
                Parents[i][j] = 'S' if P[i-1]!=T[j-1] else 'M'
            elif D[i][j] == wstawianie:
                Parents[i][j] = 'I'
            else:
                Parents[i][j] = 'D'

    idx = len(Parents[-1]) - 1
    idx2 = len(Parents) - 1
    idx_list = []
    letter = Parents[idx2][idx]
    while letter != 'X':
        if letter == 'S' or letter == 'M':
            idx -= 1
            idx2 -= 1
            if letter == 'M':
                idx_list.append(P[idx2])
        elif letter == 'I':
            idx -= 1
        else:
            idx2 -= 1

        letter = Parents[idx2][idx]
    
    idx_list.reverse()
    return ''.join(idx_list)




def longest_monotonic_subseq(T):
    P = ' ' + ''.join(sorted(T[1:]))
    D = [['\\']+[T[x] for x in range(len(T))],
         [0]+[x for x in range(len(T))],
         *[[0 for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        D[i+1][0] = P[i]
        D[i+1][1] = i

    Parents = [['\\']+[T[x] for x in range(len(T))],
         ['I' for x in range(len(T)+1)],
         *[['X' for i in range(len(T)+1)]for j in range(len(P)-1)]]

    for i in range(len(P)):
        Parents[i+1][0] = P[i]
        Parents[i+1][1] = 'D'
    Parents[1][1] = 'X'

    for i in range(2,len(D)):
        for j in range(2,len(D[0])):
            zamiana = D[i-1][j-1] + (P[i-1]!=T[j-1]) * 1000
            wstawianie = D[i][j-1] + 1
            usunięcie = D[i-1][j] + 1
            D[i][j] = min(zamiana, wstawianie, usunięcie)
            if D[i][j] == zamiana:
                Parents[i][j] = 'S' if P[i-1]!=T[j-1] else 'M'
            elif D[i][j] == wstawianie:
                Parents[i][j] = 'I'
            else:
                Parents[i][j] = 'D'

    idx = len(Parents[-1]) - 1
    idx2 = len(Parents) - 1
    idx_list = []
    letter = Parents[idx2][idx]
    while letter != 'X':
        if letter == 'S' or letter == 'M':
            idx -= 1
            idx2 -= 1
            if letter == 'M':
                idx_list.append(P[idx2])
        elif letter == 'I':
            idx -= 1
        else:
            idx2 -= 1

        letter = Parents[idx2][idx]
    
    idx
    idx_list.reverse()
    return ''.join(idx_list)