#main
from bin_tree import *


BST_tree = tree()

tree_list = {50:'A', 15:'B', 62:'C', 5:'D', 20:'E', 58:'F', 91:'G', 3:'H', 8:'I', 37:'J', 60:'K', 24:'L'}

for key, value in tree_list.items():
    BST_tree.insert(key, value)

BST_tree.print_tree()
BST_tree.print()
print(BST_tree.search(24))
BST_tree.insert(20, 'AA')
BST_tree.insert(6, 'M')
BST_tree.delete(62)
BST_tree.insert(59, 'N')
BST_tree.insert(100, 'P')
BST_tree.delete(8)
BST_tree.delete(15)
BST_tree.insert(55, 'R')
BST_tree.delete(50)
BST_tree.delete(5)
BST_tree.delete(24)
BST_tree.height()
BST_tree.print()
BST_tree.print_tree()