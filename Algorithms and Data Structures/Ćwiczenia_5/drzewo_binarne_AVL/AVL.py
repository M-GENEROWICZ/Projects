# Zaimplementuj w języku Python drzewo AVL przerabiając program z poprzedniego zadania. Klasa reprezentująca węzeł drzewa powinna zawierać dodatkowe pole wykorzystywane do  równoważenia drzewa (może to być pole przechowujące wysokość węzła). Klasa reprezentująca drzewo powinna mieć zmodyfikowane metody dodawania i usuwania węzłów (szczegóły poniżej). Po wykonaniu operacji dodawania lub usuwania węzłów odbywa się określona operacja rotacji węzłów, która przywraca zrównoważenie drzewa binarnego.

# Zaimplementuj funkcjonalności takie jak w drzewie BST w poprzednim zadaniu. Należy jednak tym razem przy dodawaniu i usuwaniu węzłów uwzględnić równoważenie drzewa.

# W przypadku braku zrównoważenia drzewa AVL konieczna jest odpowiednia rotacja konkretnych węzłów.
# Przykład uwzględniający podwójną rotację RL:



# Cyfry pod literami A, B i C są wartościami tzw. współczynnika wyważenia. Można przyjąć, że jest to różnica wysokości lewego i prawego poddrzewa.

# Współczynnik wyważenia korzenia jest mniejszy od zera, więc wymaga rotacji w lewo. Zanim zostanie wykonana dodatkowo sprawdzany jest współczynnik wyważenia prawego dziecka. Jeśli dziecko ma współczynnik wyważenia większy od zera (dłuższa lewa gałąź) to wymagana jest rotacja w prawo względem dziecka. Po niej dopiero następuje rotacja w lewo względem korzenia.

# Istnieją 4 przypadki, kiedy konieczna jest rotacja:
# LL - Wsp. węzła = -2 i  wsp. prawego potomka <=0
# RL - Wsp. węzła = -2 i  wsp. prawego potomka > 0
# RR - Wsp. węzła = 2 i  wsp. lewego potomka >= 0
# LR - Wsp. węzła = 2 i  wsp. lewego potomka < 0

# Działania:
# LL - Lewa rotacja
# LR - Lewa rotacja + prawa rotacja
# RR - Prawa rotacja
# RL - Prawa rotacja + lewa rotacja

# Należy zaimplementować funkcje, które będą realizować rotację w lewo oraz rotację w prawo (LL i RR). LR i RL są złożeniami  LL i RR.


# Każde dodanie nowego i usunięcie istniejącego węzła powinno spowodować przeliczenie na nowo wysokości jego rodzica (i dalszych przodków). Korzysta się tu z tego, że wysokość węzła jest o jeden większa od wysokości 'wyższego' potomka.

# Każda rotacja  również wymaga przeliczenia rotowanych węzłów (tylko dwóch - proszę się zastanowić których).


# W main-ie sprawdź działanie zaimplementowanego drzewa przez:

# utworzenie pustego drzewa BST
# dodanie kolejno elementy klucz:wartość -- {50:'A', 15:'B', 62:'C', 5:'D', 2:'E', 1:'F', 11:'G', 100:'H', 7:'I', 6:'J', 55:'K', 52:'L', 51:'M', 57:'N', 8:'O', 9:'P', 10:'R', 99:'S', 12:'T'} tworząc drzewo o podanej strukturze, jak na rysunku: 

# Dla porównania tak wygląda drzewo niewyważone, czyli drzewo BST:

# wyświetl drzewo 2D
# wyświetl zawartość drzewa jako listę od najmniejszego do największego klucza w formie klucz:wartość
# wyszukaj element o kluczu 10 i wypisz wartość
# usuń element o kluczu 50
# usuń element o kluczu 52
# usuń element o kluczu 11
# usuń element o kluczu 57
# usuń element o kluczu 1
# usuń element o kluczu 12
# dodaj element o kluczu 3:AA
# dodaj element o kluczu 4:BB
# usuń element o kluczu 7
# usuń element o kluczu 8
# wyświetl drzewo 2D
# wyświetl zawartość drzewa jako listę od najmniejszego do największego klucza w formie klucz:wartość
# Efekt końcowy:


class elem:
    def __init__(self, klucz, wartosc):
        self.klucz = klucz
        self.wartosc = wartosc
        self.lewe = None
        self.prawe = None
        self.wysokość = 1

    def SetHight(self):
        lewa = 0 if self.lewe is None else self.lewe.wysokość
        prawa = 0 if self.prawe is None else self.prawe.wysokość
        self.wysokość = 1 + max(lewa, prawa)



class tree:
    def __init__(self):
        self.root = None

    def rotate_left(self, node):
        if node.prawe is None:
            return node
        temp_elem = elem(node.klucz, node.wartosc)
        temp_elem.lewe = node.lewe
        temp_elem.prawe = node.prawe.lewe
        node = node.prawe
        node.lewe = temp_elem
        node.SetHight()
        node.lewe.SetHight()
        return node

    def rotate_right(self, node):
        if node.lewe is None:
            return node
        temp_elem = elem(node.klucz, node.wartosc)
        temp_elem.prawe = node.prawe
        temp_elem.lewe = node.lewe.prawe
        node = node.lewe
        node.prawe = temp_elem
        node.SetHight()
        node.prawe.SetHight()
        return node
    
    def balance(self, node):
        lewa = 0 if node.lewe is None else node.lewe.wysokość
        prawa = 0 if node.prawe is None else node.prawe.wysokość
        
        if lewa > prawa + 1: 
            left_balance = 0 if node.lewe.lewe is None else node.lewe.lewe.wysokość
            right_balance = 0 if node.lewe.prawe is None else node.lewe.prawe.wysokość
            if left_balance < right_balance:
                node.lewe = self.rotate_left(node.lewe)
            node = self.rotate_right(node)
            node.prawe.SetHight()

        elif prawa > lewa + 1:
            left_balance = 0 if node.prawe.lewe is None else node.prawe.lewe.wysokość
            right_balance = 0 if node.prawe.prawe is None else node.prawe.prawe.wysokość
            if right_balance < left_balance:
                node.prawe = self.rotate_right(node.prawe)
            node = self.rotate_left(node)
            node.lewe.SetHight()
        node.SetHight()
        return node


    def search(self, klucz):
        if self.root is None:
            return None
        else:
            return self.__search(self.root, klucz)
    
    def __search(self, node, klucz):
        if node is None:
            return None
        if node.klucz == klucz:
            return node.wartosc
        elif klucz < node.klucz:
            return self.__search(node.lewe, klucz)
        elif klucz > node.klucz:
            return self.__search(node.prawe, klucz)
    

    def insert(self, klucz, wartosc):
        self.root = self.__insert(self.root, klucz, wartosc)

    def __insert(self, node, klucz, wartosc):
        if node is None:
            return elem(klucz, wartosc)
        if klucz < node.klucz:
            node.lewe = self.__insert(node.lewe, klucz, wartosc)
        elif klucz > node.klucz:
            node.prawe = self.__insert(node.prawe, klucz, wartosc)
        else:
            node.wartosc = wartosc
        
        node.SetHight()
        return self.balance(node)


    def delete(self, klucz):
        return self._delete(self.root, klucz)


    def _delete(self, node, klucz):
        if node is None:
            return None

        if klucz == node.klucz:
            if node.lewe is None:
                return node.prawe
            elif node.prawe is None:
                return node.lewe
            else:
                temp = self.__get_min(node.prawe)
                node.klucz = temp.klucz
                node.wartosc = temp.wartosc
                node.prawe = self._delete(node.prawe, temp.klucz)

        elif klucz < node.klucz:
            node.lewe = self._delete(node.lewe, klucz)

        elif klucz > node.klucz:
            node.prawe = self._delete(node.prawe, klucz)  
        
        node.SetHight()
        return self.balance(node)                
            

    def __get_min(self, node):
        while node.lewe is not None:
            node = node.lewe
        return node

    def height(self):
        print(self.__height(self.root))
    
    def __height(self, node):
        if node is None:
            return 0
        left_height = self.__height(node.lewe)
        right_height = self.__height(node.prawe)
        return max(left_height, right_height) + 1
    


    def print_tree(self):
        print("==============")
        self.__print_tree(self.root, 0)
        print("==============")

    def __print_tree(self, node, lvl):
        if node!=None:
            self.__print_tree(node.prawe, lvl+5)

            print()
            print(lvl*" ", node.klucz, node.wartosc, node.wysokość)
     
            self.__print_tree(node.lewe, lvl+5)
 


    def print(self):
        print(self.__print(self.root)[:-1])
        
    def __print(self, node):
        if node is None:
            return ""
        left_str = self.__print(node.lewe)
        right_str = self.__print(node.prawe)
        return left_str + str(node.klucz) + ":" + str(node.wartosc) + "," + right_str
    