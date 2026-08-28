class node:
    def __init__(self,d):
        self.data=d
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insertatbegining (self,x):
        newnode=node(x)
        if self.head is None:
            self.head=newnode
    def printlist(self):
        curr=self.head
        while curr!=None:
            print(curr.data,end=" ")
            curr=curr.next
        print() 
n=int(input("Enter no of nodes:"))
l=linkedlist()
for i in range(n):
    x=int(input())
    l.insertatbegining(x)
l.printlist()    