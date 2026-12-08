# linear queue using linked ist

class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class stack:
    def __init__(self):
        self.top=None
    
    def isempty(self):
        return  self.top is None
    
    def push(self,newnode):
        newnode.next=self.top
        self.top=newnode
    
    def pop(self):
        if self.isempty():
            print("Stack is empty....")
        else:
            temp=self.top
            print("Poped Element ",temp.data)
            self.top=self.top.next 
            return temp    
        
class lqueue:
    def __init__(self):
        self.front=self.rear=None
        
    def enqueue(self, new_node):
        if self.rear:
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.front=self.rear=new_node
            
    def dequeue(self):
        temp=self.front
        print("deleted node",temp.data)
        self.front=self.front.next 
        if self.front==None:  # if there is only one node that we are deleting
            print("Queue is empty")
            self.rear=None
        temp=None 
    
    def print(self):
        temp=self.front
        while temp:
            print(temp.data, end="->")
            temp=temp.next 
        print()
        
    
    def rev(self, st):
        temp = self.front

        while temp:
            st.push(Node(temp.data))
            temp = temp.next

        temp = self.front

        while not st.isempty():
            temp.data = st.pop().data
            temp = temp.next

   
    def merge(self, que2):
        temp = que2.front

        while temp:
            self.enqueue(Node(temp.data))
            temp = temp.next

    
    def identical(self, que2):
        temp1 = self.front
        temp2 = que2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                print("Queues are not identical")
                return

            temp1 = temp1.next
            temp2 = temp2.next

        if temp1 == None and temp2 == None:
            print("Queues are identical")
        else:
            print("Queues are not identical")
            
que=lqueue()
que2=lqueue()
st=stack()
que.enqueue(Node(12))
que.enqueue(Node(72))
que.enqueue(Node(56))
que.enqueue(Node(20))
que.enqueue(Node(17))
print("Display first queue:")
que.print()
que2.enqueue(Node(22))
que2.enqueue(Node(55))
que2.enqueue(Node(54))
que2.enqueue(Node(46))
que2.enqueue(Node(13))
print("Display second queue:")
que2.print()
que.dequeue()
que.dequeue()
que.dequeue()
print("Display queue after dequeue:")
que.print()
que.rev(st)
print("Reversed Queue:")
que.print()

que.merge(que2)
print("After merging:")
que.print()
que.identical(que2)