class Node:
    def __init__(self,value):
        self.prev=None
        self.data=value 
        self.next=None
        
class LinledList:
    def __init__(self):
        self.head=None
        
    def append(self,new_node):
        temp=self.head
        if temp: # temp is not none mg while loop execute honar ani asel null tar mg else block honar
            while temp.next:
                temp=temp.next 
            temp.next=new_node
            new_node.prev=temp
            
        else: #First node
            self.head=new_node
            
    def insert(self,new_node,pos):
        temp=self.head
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
            
        else:
            p=1
            while(p!=pos-1 and temp.next):
                temp=temp.next 
                p+=1
            new_node.next=temp.next
            if temp.next: # last position
                temp.next.prev=new_node
            temp.next=new_node 
            new_node.prev=temp        
        
            
    def print(self):
            temp = self.head
            print("List elements: ")
            while temp is not None:
                print(temp.data," ")
                temp = temp.next     
                
                # print doubly list in reverse order
    def rev_print(self):
            
                temp=self.head
                print("List elements: ",end=" ")
                if temp is None:
                    return
                while temp.next:
                   # print(temp.data," ")
                    temp=temp.next 
                while(temp):
                    print(temp.data,end=" ")
                    temp=temp.prev
                
                
list1=LinledList()
list1.append(Node(12))
list1.append(Node(52))
list1.append(Node(36))
list1.append(Node(85))
list1.print()
list1.insert(Node(5),1)
list1.print()
list1.insert(Node(55),4)
list1.print()
list1.rev_print()
list1.print()
