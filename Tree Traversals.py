class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class Bst:
    def __init__(self):
        self.root = None
    def create(self, val):
        if self.root == None:
            self.root = Node(val)
        else:
            current = self.root
            while True:
                if val > current.data:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                elif val < current.data:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                else:
                    break
def pre(root):
    if root == None:
        return
    print(root.data,end=" ")
    pre(root.left)
    pre(root.right)
        
def inor(root):
    if root == None:
        return
    inor(root.left)
    print(root.data,end=" ")
    inor(root.right)
    
def post(root):
    if root == None:
        return
    post(root.left)
    post(root.right)
    print(root.data,end=" ")
    
        
for _ in range(int(input())):
    bst = Bst()
    n = int(input())
    nodes = list(map(int,input().split()))
    for i in range(n):
        bst.create(nodes[i])
    pre(bst.root)
    print()
    inor(bst.root)
    print()
    post(bst.root)     
    print()
    print()