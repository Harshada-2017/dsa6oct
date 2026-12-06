class Node:
    def __init__(self,pid,name,priority):
        self.pid=pid
        self.name=name
        self.priority=priority
        self.next=None
class En():
    def __init__(self):
        self.front=self.rear=None
        
    def enqueu(self,newnode):
        if self.front==None or newnode.priority<self.front.priority:
            newnode.next=self.front #nnn=sf
            self.front=newnode #sf=nn
            
            if self.rear==None:
                self.rear=newnode
        else:
            temp=self.front
            
            while temp.next and temp.next.priority<=newnode.priority:
                temp=temp.next   
            
            newnode.next=temp.next #nn=tn
            temp.next=newnode #tn=nn
            
            if newnode.next==None:
                self.rear=newnode
                
    def next(self):
        if self.front==None:
            print("Queue is empty")
        else:
            print("Next patient",self.front.name)
            
    def dequeue(self):
        if self.front==None:
            print("List is empty:")
        else:
            temp=self.front
            print("Deleted data",temp.pid,temp.name)
            self.front=self.front.next 
            
        if self.front==None:
            self.rear=None
            
        temp=None
    def print(self):
        if self.front==None:
            print("List is empty")
        else:
            temp=self.front
            while temp:
                print("Details",temp.pid,temp.name)
                temp=temp.next
que=En()
que.enqueu(Node(101,"raghav",2))
que.enqueu(Node(102,"ra",3))
que.enqueu(Node(103,"rav",1))
que.enqueu(Node(104,"raav",2))

print("All the patients")
que.print()

print("h")
que.next()
 
que.dequeue()

que.print()