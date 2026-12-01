# Online Examination Result Management- An examination department stores student examination scores in a BST. Each score is inserted as a node.
# Tasks:
# 1.	Insert the following examination scores out of 100 into the BST. 
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
# 2.	Display scores in ascending order.
# 3.	Find the highest and lowest scores.
# 4.	Count the number of students scoring above 50.
# 5.	Search for a particular score.
# 6.	Delete the node 67
# 7.	Find the average of all scores.

class Node():
    def __init__(self,scores):
        self.data=scores
        self.left=None
        self.right=None
        
class exam():
    def __init__(self):
        self.root=None
        
    def insert(self,newnode):
        if self.root==None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if newnode.data<temp.data:
                    if temp.left==None:
                        temp.left=newnode
                        break
                    else:
                        temp=temp.left
                else:
                    if temp.right==None:
                        temp.right=newnode
                        break
                    else:
                        temp=temp.right
        
         
    def inorder(self,rt):
        if rt is None:
            return rt
            
        self.inorder(rt.left)
        print(rt.data)
        self.inorder(rt.right)
        
    def minmax(self):
        temp=self.root
        while temp.right:
            temp=temp.right
        print("Max:",temp.data)
        temp=self.root
        while temp.left:
            temp=temp.left
        print("Max:",temp.data)
            
            
    def count(self,rt):
        if rt is None:
            return 0

        if rt.data>50:
            return 1+self.count(rt.right)+(self.count(rt.left))
        else:
            return +self.count(rt.right)+(self.count(rt.left))
                                          
    def delete(self,rt,val):
        if rt is None:
            return rt

        if val<rt.data:
            rt.left=self.delete(rt.left,val)
        elif val>rt.data:
            rt.right=self.delete(rt.right,val)
        else:
            if rt.left==None:
                return rt.right
            if rt.right==None:
                return rt.left

            succ=self.get_successor(rt)
            rt.data=succ
            rt.right.right=self.delete(rt.right,succ.data)
        return rt 
    def get_successor(rt):
        temp=temp.right
        while temp.left:
            print(rt.data)
            return temp
        
    def search(self,key):
            temp=self.root
            while temp:
                if temp.data==key:
                    return True
                elif key<temp.data:
                    temp=temp.left
                else:
                    temp=temp.right
            return False 
    def sum(self,rt):
        if rt is None:
            return 0
        return rt.data+self.sum(rt.left)+self.sum(rt.right)
    
    def total(self,rt):
        if rt is None:
            return 0
        return 1+self.total(rt.left)+self.total(rt.right)
b1=exam()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(4))
b1.insert(Node(65))
b1.insert(Node(4565))
b1.insert(Node(500))
print("\nInorder: ")
b1.inorder(b1.root)
b1.minmax()
b1.delete(b1.root,4)
print("\n After deletion:",end=" ")
b1.inorder(b1.root)
if b1.search(65):
    print("\n Found the node")
else:
    print("\n Not Found")
        
s=b1.sum(b1.root)
c=b1.total(b1.root)
avg=s/c

print(avg)
print(b1.count(b1.root))
        
            