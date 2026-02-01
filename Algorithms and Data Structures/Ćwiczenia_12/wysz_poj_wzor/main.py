#main
import time
def naiw(S, W):
    m = 0
    dop = []
    l = 0
    while len(S) - m >= len(W):
        i = 0
        while i < len(W) and S[m + i] == W[i]:
            l += 1  
            i += 1
        if i == len(W):
            dop.append(m)
        else:
            l += 1
        m += 1
    return dop, l

def hash(word, N, d, q):
    hw = 0
    for i in range(N):
        hw = (hw * d + ord(word[i])) % q
    return hw


def RabinKarp(S, W):
    d = 256
    q = 101    
    N = len(W)
    M = len(S)
    dop = []
    l = 0
    col = 0
    hW = hash(W, N, d, q)
    for m in range(M - N + 1): 
        hS = hash(S[m:m+N], N, d, q)
        l += 1
        if hS == hW:
            l += 1
            if S[m:m+N] == W:
                dop.append(m)
            else:
                col += 1
    return dop, l, col

def rolling_hash(prev_hash, left_char, right_char, d, h, q):
    new_hash = (d * (prev_hash - ord(left_char) * h) + ord(right_char)) % q
    if new_hash < 0:
        new_hash += q
    return new_hash

def rolling_RabinKarp(S, W):
    d = 256 
    q = 101 
    N = len(W)
    M = len(S)

    dop = []
    l = 0   
    col = 0 

    h = 1
    for _ in range(N - 1):
        h = (h * d) % q


    hW = hash(W, N, d, q)
    hS = hash(S, N, d, q)

    for m in range(M - N + 1):
        l += 1
        if hS == hW:
            l += 1
            if S[m:m + N] == W:
                dop.append(m)
            else:
                col += 1
        if m < M - N:
            hS = rolling_hash(hS, S[m], S[m + N], d, h, q)

    return dop, l, col

def kmp_table(W):
    T = [-1] + [0] * len(W)  # T ma długość len(W)+1
    pos = 1
    cnd = 0

    while pos < len(W):
        if W[pos] == W[cnd]:
            T[pos] = T[cnd]
        else:
            T[pos] = cnd
            cnd = T[cnd]
            while cnd >= 0 and W[pos] != W[cnd]:
                cnd = T[cnd]
        pos += 1
        cnd += 1

    T[pos] = cnd  # ustaw ostatni element
    return T


def kmp_search(S, W):
    dop = []
    por = 0
    m = 0
    i = 0
    T = kmp_table(W)
    while m < len(S):
        por += 1
        if W[i] == S[m]:
            m += 1
            i += 1
            if i == len(W):
                dop.append(m - i)
                i = T[i]
        else:
            i = T[i]
            if i < 0:
                m += 1
                i += 1
    return dop, por, T



with open("lotr.txt", encoding='utf-8') as f:
        text = f.readlines()
S = ' '.join(text).lower()
W = "time."

t_start = time.perf_counter()
dop, l_por = naiw(S, W)
t_stop = time.perf_counter()

print(f'{len(dop)} ;{l_por} ;{t_stop-t_start}')

t_start = time.perf_counter()
dop, l_por, col = RabinKarp(S, W)
t_stop = time.perf_counter()

print(f'{len(dop)} ;{l_por} ;{col} ;{t_stop-t_start}')

t_start = time.perf_counter()
dop, l_por, col = rolling_RabinKarp(S, W)
t_stop = time.perf_counter()

print(f'{len(dop)} ;{l_por} ;{col} ;{t_stop-t_start}')

t_start = time.perf_counter()
dop, l_por, T = kmp_search(S, W)
t_stop = time.perf_counter()

print(f'{len(dop)} ;{l_por} ;{T}')
