#main
import time


def hash(word, N, d, q):
    hw = 0
    for i in range(N):
        hw = (hw * d + ord(word[i])) % q
    return hw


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

def rolling_RabinKarp_multi(S, W):
    d = 256
    q = 101
    M = len(S)

    dop = [[] for _ in W]
    l = 0
    col = 0

    for i, word in enumerate(W):
        N = len(word)
        if M < N:
            continue

        h = 1
        for _ in range(N - 1):
            h = (h * d) % q

        hW = hash(word, N, d, q)
        hS = hash(S[:N], N, d, q)

        for m in range(M - N + 1):
            l += 1
            if hS == hW:
                l += 1
                if S[m:m + N] == word:
                    dop[i].append(word)
                    dop[i].append(m)
                else:
                    col += 1
            if m < M - N:
                hS = rolling_hash(hS, S[m], S[m + N], d, h, q)

    for i in range(len(W)):
        if not dop[i]:
            dop[i].append(W[i]) 

    return dop, l, col


def rolling_RabinKarp_multi_hashlist(S, W):
    d = 256
    q = 101
    M = len(S)

    lengths = []
    patterns_by_len = []
    for w in W:
        L = len(w)
        if L not in lengths:
            lengths.append(L)
            patterns_by_len.append([w])
        else:
            idx = lengths.index(L)
            patterns_by_len[idx].append(w)

    results = [[] for _ in W]
    total_checks = 0
    collisions = 0

    for idx_len, N in enumerate(lengths):
        patterns = patterns_by_len[idx_len]
        if M < N:
            continue

        h = 1
        for _ in range(N - 1):
            h = (h * d) % q

        pattern_hashes = [hash(w, N, d, q) for w in patterns]

        hS = hash(S[:N], N, d, q)

        for i in range(M - N + 1):
            total_checks += 1
            if hS in pattern_hashes:
                for j, hw in enumerate(pattern_hashes):
                    if hw == hS:
                        total_checks += 1
                        if S[i:i+N] == patterns[j]:
                            orig_idx = W.index(patterns[j])
                            results[orig_idx].append(i)
                        else:
                            collisions += 1
            if i < M - N:
                hS = rolling_hash(hS, S[i], S[i + N], d, h, q)

    return results, total_checks, collisions




def test1(S, W):
    t_start = time.perf_counter()
    _ = rolling_RabinKarp(S, W[0])
    t_stop = time.perf_counter()
    print({t_stop-t_start})

    t_start = time.perf_counter()
    _ = rolling_RabinKarp_multi_hashlist(S, W)
    t_stop = time.perf_counter()
    print({t_stop-t_start})

def test2(S, W):
    dop, l, col = rolling_RabinKarp_multi_hashlist(S, W)
    
    total_hits = 0
    print("Wzorzec - liczba trafień:")
    for i, positions in enumerate(dop):
        word = W[i]
        count = len(positions)
        total_hits += count
        print(f"{word}: {count}")
    
    print(f"\nŁączna liczba poprawnych trafień: {total_hits}")
    print(f"Liczba fałszywych trafień (kolizje): {col}")





def main():
    with open("lotr.txt", encoding='utf-8') as f:
        text = f.readlines()
    S = ' '.join(text).lower()
    W = ['gandalf', 'looking', 'blocked', 'comment', 'pouring', 'finally', 'hundred', 'hobbits', 'however', 'popular', 'nothing', 'enjoyed', 'stuffed', 'relaxed', 'himself', 'present', 'deliver', 'welcome', 'baggins', 'further']

    test = input()
    if test == '1':
        test1(S, W)
    elif test == '2':
        test2(S, W)
    else:
        print("Nie ma takiego testu")
    
    


if __name__ == "__main__":
    main()
