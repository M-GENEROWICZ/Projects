#main
from AVL import *

bst = tree()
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