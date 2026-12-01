class Node:
    def __init__(self,value):
        self.left= None
        self.data= value
        self.right= None

class BST:
    def __init__(self):
        self.root =None
        
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp = self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                    else:
                        temp = temp.right
    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end="")
            self.inorder(rt.right)
    
    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end="")
            self.preorder(rt.left)
            self.preorder(rt.right)
    
    def postorder(self,rt):
        if rt is None:
            return 
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end="")
    
    def findmaximum(self):
        temp = self.root
        while temp.left:
            temp = temp.left
        print("Min",temp.data)
        while temp.right:
            temp = temp.right
        print("Max",temp.data)

b1= BST()
b1.insert(Node(100))
b1.insert(Node(500))
b1.insert(Node(1000))
b1.insert(Node(5000))
b1.insert(Node(10000))
print("Inorder")
b1.inorder(b1.root)
print("No of nodes:",b1.cnt)
print("Preorder")
b1.preorder(b1.root)
print("Postorder")
b1.postorder(b1.root)
b1.findmaximum()