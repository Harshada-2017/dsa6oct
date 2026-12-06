class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push - Book ticket
    def push(self, ticket):
        newnode = Node(ticket)
        newnode.next = self.top
        self.top = newnode

        print("Ticket booked successfully")

    # Display all tickets
    def display(self):
        if self.top is None:
            print("No tickets booked")
        else:
            temp = self.top

            while temp is not None:
                print(temp.data)
                temp = temp.next

    # Pop - Cancel ticket
    def pop(self):
        if self.top is None:
            print("No tickets to cancel")
        else:
            print("Cancelled ticket:", self.top.data)
            self.top = self.top.next
            
    # Search ticket
    def search(self, ticket):
        temp = self.top
        while temp is not None:
            if temp.data == ticket:
                print("Ticket found")
                return
            temp = temp.next

        print("Ticket not found")

    # Count tickets
    def count(self):
        temp = self.top
        c = 0
        while temp is not None:
            c = c + 1
            temp = temp.next

        print("Total booked tickets:", c)


# Object creation
s = Stack()

s.push(101)
s.push(102)
s.push(103)

print("Booked tickets:")
s.display()

s.pop()

s.search(102)

s.count()