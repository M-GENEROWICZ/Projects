from wyznacznik import *

m1 = Matrix(
      [
     [0 , 1 , 1 , 2 , 3],
     [4 , 2 , 1 , 7 , 3],
     [2 , 1 , 2 , 4 , 7],
     [9 , 1 , 0 , 7 , 0],
     [1 , 4 , 7 , 2 , 2]
    ])

print(m1)
print(matrix_swich(m1))


m2 = Matrix([
    [5,1,1,2,3],
    [4,2,1,7,3],
    [2,1,2,4,7],
    [9,1,0,7,0],
    [1,4,7,2,2]
])

print(cutter(m2))

print(det_chio(m2))
print(det_chio(m1))