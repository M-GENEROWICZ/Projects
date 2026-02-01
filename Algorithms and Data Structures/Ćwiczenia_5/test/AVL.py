class Node:
    def __init__(self, key, value):
        self.key = key
        self.left = None
        self.right = None
        self.value = value
        self.height = 1
    def setHeight(self):
        leftHeight = 0 if self.left is None else self.left.height
        rightHeight = 0 if self.right is None else self.right.height
        self.height = 1 + max(leftHeight, rightHeight)

class AVL:

    def __init__(self):
        self.root = None

    def _rotateRight(self, node: Node):
        left = node.left
        node.left = left.right
        left.right = node
        node.setHeight()
        left.setHeight()
        return left
    
    def _rotateLeft(self, node: Node):
        right = node.right
        node.right = right.left
        right.left = node
        node.setHeight()
        right.setHeight()
        return right
    
    def _balance(self, node: Node):
        leftHeight = 0 if node.left is None else node.left.height
        rightHeight = 0 if node.right is None else node.right.height
        if leftHeight > rightHeight + 1:
            left = node.left
            leftLeftHeight = 0 if left.left is None else left.left.height
            leftRightHeight = 0 if left.right is None else left.right.height
            if leftLeftHeight >= leftRightHeight:
                return self._rotateRight(node)
            else:
                node.left = self._rotateLeft(left)
                return self._rotateRight(node)
        elif rightHeight > leftHeight + 1:
            right = node.right
            rightLeftHeight = 0 if right.left is None else right.left.height
            rightRightHeight = 0 if right.right is None else right.right.height
            if rightRightHeight >= rightLeftHeight:
                return self._rotateLeft(node)
            else:
                node.right = self._rotateRight(right)
                return self._rotateLeft(node)
        return node
    
    def _search(self, key, node: Node):
        if node.key == key:
            return node.value
        elif key < node.key:
            return self._search(key, node.left)
        else:
            return self._search(key, node.right)
        
    def search(self, key):
        return self._search(key, self.root)
    
    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node: Node, key, value):
        if node is None:
            return Node(key, value)
        if key == node.key:
            node.value = value
            return
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        else:
            node.right = self._insert(node.right, key, value)
        node.setHeight()
        node = self._balance(node)
        return node
    
    def _min(self, node: Node):
        while node.left is not None:
            node = node.left
        return node.key, node.value
    
    def _delete(self, node: Node, key):
        if node is None:
            return node
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            node.key, node.value = self._min(node.right)
            node.right = self._delete(node.right, node.key)
        node.setHeight()
        node = self._balance(node)
        return node
    
    def delete(self, key):
        self.root = self._delete(self.root, key)
    
    def _print(self, node: Node):
        if node is None:
            return
        self._print(node.left)
        print(f"{node.key} {node.value}", end=", ")
        self._print(node.right)

    def print(self):
        self.first_print = True
        self._print(self.root)
        print()
            
    def _height(self, node: Node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))
    
    def height(self):
        return self._height(self.root)
    
    def print_tree(self):
        print("==============")
        self.__print_tree(self.root, 0)
        print("==============")

    def __print_tree(self, node: Node, lvl):
        if node!=None:
            self.__print_tree(node.right, lvl+7)
            print()
            print(lvl*" ", node.key, node.value, node.height)
     
            self.__print_tree(node.left, lvl+7)

bst = AVL()
vals = {50:'A', 15:'B', 62:'C', 5:'D', 2:'E', 1:'F', 11:'G', 100:'H', 7:'I', 6:'J', 55:'K', 52:'L', 51:'M', 57:'N', 8:'O', 9:'P', 10:'R', 99:'S', 12:'T'}
for key in vals:
    bst.insert(key, vals[key])
bst.print_tree()
bst.print()
print(bst.search(10))
bst.delete(50)
bst.delete(52)
bst.delete(11)
bst.delete(57)
bst.delete(1)
bst.delete(12)
bst.insert(3, 'AA')
bst.insert(4, 'BB')
bst.delete(7)
bst.delete(8)
bst.print_tree()
bst.print()