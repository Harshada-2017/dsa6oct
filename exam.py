# Linked List
# A supermarket maintains product information using a singly linked list. Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.

class Node:
    def __init__(self,pid,pname,quantity,price):
        self.pid=pid
        self.pname=pname
        self.quantity=quantity
        self.price=price
        self.next=None
        
class supermarket:
    def __init__(self):
        self.head=None

    def insert(self,newnode):
        
        if self.head==None:
            self.head=newnode
        else:
            temp=self.head
            
            while temp.next:
                temp=temp.next
            temp.next=newnode
            
    def search(self,val):
        if self.head==None:
            print("List is empty")
        else:
            temp=self.head
            while temp:
                if temp.pid==val:
                    print("Found",temp.pid)
                    return
                else:
                    temp=temp.next

                if temp.next==None:
                    print("Product not found")
                    break
                
    def update(self,val,nqty):
        temp=self.head
        while temp:
            if temp.pid==val:
                temp.quantity=nqty
                return
            else:
                temp=temp.next

        print("product id  not found")

    def delete(self,val):
        if self.head==None:
            print("List is empty")
            return

        temp=self.head
        prev=None

        while temp:
            if temp.pid==val:
                break
            else:
                prev=temp
                temp=temp.next
                
            if temp.next==None:
                print("value is not present in the list")

            else:
                prev.next=temp.next
                temp=None
                print("Deleted")

    def display(self):
        temp=self.head
        if self.head==None:
            print("List is empty:")
            return
                
        else:
            temp=self.head
            while temp:
                print("Data",temp.pid,temp.pname)
                temp=temp.next
    def highest(self):
        if self.head==None:
            print("List is empty")
            return

        else:
            temp=self.head
            max=self.head
            while temp:
                if max.price>temp.price:
                    max=temp
                else:
                    temp=temp.next
            print("Details print kar")

    def low(self,limit):
        if self.head==None:
            print("List is empty")
            return
        temp=self.head
        found=True
        while temp:
            if temp.quantity<limit:
                print("details",temp.pid)
            
            temp=temp.next
        if found==False:
            print("stock is okay")
                
                
s=supermarket()
s.insert(Node(101,"Pen",50,10))
s.insert(Node(102,"Pencil",10,100))
s.insert(Node(103,"book",12,500))
s.insert(Node(104,"eraser",5,5))

s.display()
s.search(102)
s.update(102,25)
s.delete(103)
s.display()
s.highest()
s.low(20)
            