#main
from tab_miesz import *

def test_1(c1 = 1, c2 = 0):
    hash_table = tab_miesz(13, c1, c2)

    for i in range(1, 16):
        if i == 6:
            hash_table.insert(18, chr(64+i))
        elif i == 7:
            hash_table.insert(31, chr(64+i))
        else:
            hash_table.insert(i, chr(64+i))

    print(hash_table)

    print(hash_table.search(5))
    print(hash_table.search(14))

    hash_table.insert(5, 'Z')

    print(hash_table.search(5))

    hash_table.remove(5)

    print(hash_table)

    print(hash_table.search(31))

    hash_table.insert(31, 'W')

    print(hash_table)




def test_2(c1 = 1, c2 = 0):
    hash_table = tab_miesz(13, c1, c2)

    for i in range(1, 16):
        hash_table.insert(i * 13, chr(64+i))

    print(hash_table)

print("Test 1 (c1 = 1, c2 = 0):")
test_1()
print("\n\nTest 1 (c1 = 0, c2 = 1):")
test_1(0, 1)
print("\n\nTest 2 (c1 = 1, c2 = 0):")
test_2()
print("\n\nTest 2 (c1 = 0, c2 = 1):")
test_2(0, 1)