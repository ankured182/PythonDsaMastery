#singly linked list implementation in python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

a=Node(1)
b=Node(2)   
c=Node(3)

a.next=b
b.next=c

print("Value of a=", a.data)
print("Value of b=", a.next.data)
print("Value of c=", a.next.next.data)