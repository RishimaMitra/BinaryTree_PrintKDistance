class Node:
    def __init__(self,data):
       self.data = data
       self.left=None
       self.right=None


    
def print_K_Distance(root,k):
    if root == None:
        return
    if k==0:
        print(root.data, end=" ")
    else:
        print_K_Distance(root.left,k-1)
        print_K_Distance(root.right,k-1)

def main():
    root = Node(1)
    root.left= Node(2)
    root.left.left = Node(3)
    root.left.right=Node(4)
    root.right = Node(6)
    root.right.left=Node(7)
    root.right.right=Node(8)

    k=2
    print("The node values at a distance ",k," from the root node are:")
    print_K_Distance(root,k)

    print()

if __name__ =="__main__":
    main()


