class  node : 
    def __init__(self,data):
        self.data = data 
        self.next = None

class linkedlist :
    def __init__(self):
        self.head = None
    # for the insertion of the node at the beginning of the linked list we have to make the new node point to the head and then make the head point to the new node.
    def insert_beg(self,data):
        nb = node(data)
        nb.next = self.head
        self.head = nb
        #for the first time when the list is empty and we are inserting the first node then we have to make the head point to the new node.
    def insert_end(self,data):
        ne = node(data)
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = ne

    def display(self):
        if self.head == None:
            print("List is empty")
        else:
            temp = self.head
            while temp:
                print(temp.data,"-->",end=" ")
                temp = temp.next
# drive code

l = linkedlist()
n= node(10)
l.head = n
n1 = node(20)
n.next = n1
n2 = node(30)
n1.next = n2
l.display()
print( end = "\n")
l.insert_beg(100)
l.display()
print ( end = "\n")
l.insert_end(300)
l.display()
