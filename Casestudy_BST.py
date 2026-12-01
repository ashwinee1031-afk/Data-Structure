#Hospital token management system.
#A hospital maintains patient token numbers in BST
#Each token number is unique and the hospital wants to retrieve patient records efficiently
#1. insert following token numbers in BST 50,30,70,20,40,60,80,10
#2. search for token no 40
#3. display all token numbers in sorted order 

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:

    # Insert a token number
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)

        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # Search a token number
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        elif key < root.data:
            return self.search(root.left, key)

        else:
            return self.search(root.right, key)

    # Display tokens in sorted order
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Find smallest token number
    def smallest(self, root):
        if root is None:
            return None

        while root.left:
            root = root.left

        return root.data

    # Find largest token number
    def largest(self, root):
        if root is None:
            return None

        while root.right:
            root = root.right

        return root.data

    # Delete a token number
    def delete(self, root, key):
        if root is None:
            return root

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Node has no child or one child
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # Node has two children
            temp = root.right
            while temp.left:
                temp = temp.left

            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root


# Main Program
tree = BST()
root = None

# 1. Insert token numbers
tokens = [50, 30, 70, 20, 40, 60, 80, 10]

for token in tokens:
    root = tree.insert(root, token)

print("Hospital Token Management System")

print("\n1. Inserted Token Numbers:")
tree.inorder(root)

# 2. Search token number 40
print("\n\n2. Search Token Number 40:")
if tree.search(root, 40):
    print("Token 40 Found")
else:
    print("Token 40 Not Found")

# 3. Display sorted token numbers
print("\n3. Tokens in Sorted Order:")
tree.inorder(root)

# 4. Find smallest and largest
print("\n\n4. Smallest Token Number:", tree.smallest(root))
print("Largest Token Number:", tree.largest(root))

# 5. Delete token number 70
root = tree.delete(root, 70)

print("\n\n5. After Deleting Token 70:")
tree.inorder(root)

print()


