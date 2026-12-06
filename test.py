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
                temp=None
                   
    def print(self):
        if self.isempty():
            print("Stack is empty...")
        else:
            print("Stack contains...")
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
                
    def rev_string(self):
        s=input("Enter a string:")
        temp=[]
        
        for i in s:
            temp.append(i)
            
        rev=""
        
        while len(temp)>0:
            rev=rev+temp.pop()
            
        print("Reversed string:",rev)
    # Reverse stack using another stack     
    def rev(self):
        temp=self.top
        while temp:
            st1.push((Node(temp.data)))
            temp=temp.next
        print("After reversed")
st=stack()
st1=stack()
st.push(Node(10))
st.push(Node(50))
st.push(Node(70))
st.push(Node(30))
st.push(Node(40))
st.print()
st.pop()
st.pop()
st.pop()
print("After pop ")
st.print()
st.rev_string()
st.rev()
st1.print()