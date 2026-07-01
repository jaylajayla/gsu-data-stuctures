"""
This program is to test AVL trees
Author: Jayla Lay
"""
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def is_valid_AVL_tree(root):
    def check(node):
        if node is None:
            return True, True, -1, float("inf"), float("-inf")

        lBST, lBal, lH, lMin, lMax = check(node.left)
        rBST, rBal, rH, rMin, rMax = check(node.right)

        isBST = lBST and rBST and lMax < node.val < rMin
        isBal = lBal and rBal and abs(lH - rH) <= 1
        height = 1 + max(lH, rH)

        return isBST, isBal, height, min(lMin, node.val), max(rMax, node.val)

    bst, bal, _, _, _ = check(root)
    return bst and bal

def build_tree(level):
    if not level:
        return None
    nodes = [None if v is None else Node(v) for v in level]
    kids = nodes[::-1]
    root = kids.pop()
    for n in nodes:
        if n:
            if kids:
                n.left = kids.pop()
            if kids:
                n.right = kids.pop()
    return root

#driver code
#case 1: valid AVL (3,1,5,4,8)
tree1 = build_tree([3,1,5,None,None,4,8])
print(is_valid_AVL_tree(tree1))

#case 2: invalid (balanced but not BST)
tree2 = build_tree([3,1,5,4,2])
print(is_valid_AVL_tree(tree2))

#case 3: invalid (BST but not balanced)
tree3 = build_tree([3,1,5,None,None,4,8,None,None,None,None,9])
print(is_valid_AVL_tree(tree3))