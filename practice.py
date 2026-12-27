class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def insertBeg(self,data):
        newnode = Node(data)
        if self.head is None:
            self.head=self.tail=newnode
            return
        newnode.next=self.head
        self.head=newnode
    def insertLast(self):
        newnode =Node(data)
        if self.head is None:
            self.head=self.tail=newnode
            return
        self.tail.next=newnode
        self.tail=newnode
    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data , " -> ",end="")
            temp=temp.next
        print("None")
    
sl=LinkedList()
sl=LinkedList()
sl.insertBeg(20)
sl.insertBeg(50)
sl.insertBeg(58)
sl.display()