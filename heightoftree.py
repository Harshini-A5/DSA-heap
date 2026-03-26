#calculate the height of the tree
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def height(root):
    if not root:
        return 0
    return 1+max(height(root.left),height(root.right))

root=node(int(input("enter root value:")))
root.left=node(int(input("enter left child value:")))
root.right=node(int(input("enter right child value:")))
print("height level of the tree:",height(root))'''


'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def height(root):
    if not root:
        return 0
    return 1+max(height(root.left),height(root.right))

root=node(int(input("enter root value:")))
root.left=node(int(input("enter left child value:")))
root.right=node(int(input("enter right child value:")))
root.left.left=node(int(input("enter next value1:")))
root.right.left=node(int(input("enter next vale2:")))
root.right.right=node(int(input("enter next vale3:")))
root.left.right=node(int(input("enter next vale4:")))
print("height level of the tree:",height(root))'''

#code to count the nodes
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def count_nodes(root):
    if not root:
        return 0
    return 1+count_nodes(root.left)+count_nodes(root.right)
root=node(int(input("enter root:")))
root.left=node(int(input("enter left child value:")))
root.right=node(int(input("enter right child value:")))
print("the count of nodes:",count_nodes(root))'''

#code to search an element tree DS
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def search(root,key):
    if not root:
        return False
    if root.data==key:
        return True
    return search(root.left,key) or search(root.right,key)


root=node(int(input("enter root:")))
root.left=node(int(input("enter left child value:")))
root.right=node(int(input("enter right child value:")))
root.left.left=node(int(input("enter next value1:")))
root.right.left=node(int(input("enter next vale2:")))
root.right.right=node(int(input("enter next vale3:")))
root.left.right=node(int(input("enter next vale4:")))
key=int(input("enter a value to search:"))
if search(root,key):
    print("value found!!!!!")
else:
    print("not found.....")'''


#