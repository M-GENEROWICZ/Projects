# W tej metodzie obliczenie wyznacznika macierzy kwadratowej o rozmiarze nxn (gdzie n>2) można sprowadzić do obliczenia wyznacznika macierzy o rozmiarze (n-1)x(n-1), której elementami są wartości wyznaczników macierzy 2x2 powstałych z odpowiednich elementów macierzy nxn (które już dają się trywialnie policzyć - liczenie 'na krzyż'). Powstaje tu klasyczny schemat obliczeń rekurencyjnych (obliczenie dla n wyraża się za pomocą obliczenia dla n-1). Zaimplementuj metodę Chio korzystając z reprezentacji macierzy w postaci klasy stworzonej w ćwiczeniu 1 oraz z poniższego wzoru:

# ∣∣∣∣∣𝑎1,1⋮𝑎𝑛,1…⋱…𝑎1,𝑛⋮𝑎𝑛,𝑛∣∣∣∣∣=1𝑎𝑛−21,1∣∣∣∣∣∣∣∣∣∣∣∣∣∣𝑎1,1𝑎2,1𝑎1,2𝑎2,2∣∣∣⋮∣∣∣𝑎1,1𝑎𝑛,1𝑎1,2𝑎𝑛,2∣∣∣…∣∣∣∣𝑎1,1𝑎𝑖,1𝑎1,𝑗𝑎𝑖,𝑗∣∣∣∣…∣∣∣𝑎1,1𝑎2,1𝑎1,𝑛𝑎2,𝑛∣∣∣⋮∣∣∣𝑎1,1𝑎𝑛,1𝑎1,𝑛𝑎𝑛,𝑛∣∣∣∣∣∣∣∣∣∣∣∣∣∣

# [ze strony: https://matematyka.pl/viewtopic.php?t=360950]

# Sprawdź wynik dla przykładowej macierzy:
# [

# [5 , 1 , 1 , 2 , 3],

# [4 , 2 , 1 , 7 , 3],

# [2 , 1 , 2 , 4 , 7],

# [9 , 1 , 0 , 7 , 0],

# [1 , 4 , 7 , 2 , 2]

# ]

# (wynik: -1396)



# Zaproponuj i zaimplementuj rozwiązanie problemu przy liczeniu wyznacznika macierzy typu:
#   [
#      [0 , 1 , 1 , 2 , 3],
#      [4 , 2 , 1 , 7 , 3],
#      [2 , 1 , 2 , 4 , 7],
#      [9 , 1 , 0 , 7 , 0],
#      [1 , 4 , 7 , 2 , 2]
#     ]

# (wynik: -236)


class Matrix:
    def __init__(self, builder, default_value=0):
        if isinstance(builder, tuple):
            self.__matrix = [[default_value for i in range(builder[1])] for j in range(builder[0])]
        else:
            self.__matrix = builder

    def __str__(self):
        return '\n| '+' |\n| '.join(['\t'.join([str(i) for i in row]) for row in self.__matrix])+ " |\n"
    
    def size(self):
        return len(self.__matrix), len(self.__matrix[0])
    
    def __add__(self, other):
        if self.size() != other.size():
            return None
        return Matrix([[self.__matrix[i][j] + other.__matrix[i][j] for j in range(len(self.__matrix[0]))] for i in range(len(self.__matrix))])
    
    def __mul__(self, other):
        if self.size()[1] != other.size()[0]:
            return None
        return Matrix([[sum([self.__matrix[i][k] * other.__matrix[k][j] for k in range(self.size()[1])]) for j in range(other.size()[1])] for i in range(self.size()[0])])
    
    def __getitem__(self, coord):
        row, col = coord
        return self.__matrix[row][col]


def transpose(matrix):
    return Matrix([[matrix[j,i] for j in range(matrix.size()[0])] for i in range(matrix.size()[1])])



def matrix_swich(matrix):
    swich_list = [[matrix[(j,i)] for i in range(matrix.size()[1])] for j in range(matrix.size()[0])]
    for i in range(matrix.size()[1]):
        if (swich_list[i][0] != 0):
            swich_list[i] , swich_list[0] = swich_list[0] , swich_list[i]
            return Matrix(swich_list)
    return None
        
def det2x2(matrix):
    return matrix[0,0]*matrix[1,1] - matrix[0,1]*matrix[1,0]

def cutter(matrix):
    size = matrix.size()[0]
    return Matrix([[det2x2(Matrix([[matrix[(0,0)],matrix[(0,j)]],[matrix[(i,0)],matrix[(i,j)]]]))
                for j in range(1,size)]
                for i in range(1,size)])

def det_chio(matrix):
    if matrix.size()[0] != matrix.size()[1]:
        return None
    if matrix.size()[0] == 2:
        return det2x2(matrix)
    else:
        if matrix[(0,0)] == 0:
            matrix = matrix_swich(matrix)
            multi = -1/matrix[(0,0)]**(matrix.size()[0]-2)
            if matrix == None:
                return None
        else:
            multi = 1/matrix[(0,0)]**(matrix.size()[0]-2)
    return multi*det_chio(cutter(matrix))
        