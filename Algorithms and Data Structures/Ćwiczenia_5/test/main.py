#test main
#main
from AVL import *

bst = AVL()
vals = {50:'A', 15:'B', 62:'C', 5:'D', 2:'E', 1:'F', 11:'G', 100:'H', 7:'I', 6:'J', 55:'K', 52:'L', 51:'M', 57:'N', 8:'O', 9:'P', 10:'R', 99:'S', 12:'T'}
for key in vals:
    bst.insert(key, vals[key])
bst.print_tree()
bst.print()