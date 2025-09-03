class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
    
    def insert_on_top(self,data):
        new=Node(data)  
        if self.head == None:
            self.head=new
            return
        new.next=self.head
        self.head=new
    
    def append(self,data):
        new=Node(data)
        if self.head == None:
            self.head=new
            return
        curr=self.head
        while curr.next:
            curr=curr.next
        curr.next=new
    
    def insert(self,data,index):
        if self.head is None:
            raise Exception("Linked list is empty")
        if index==0:
            self.insert_on_top(data)
            return
        count=0
        curr=self.head
        while curr:
            if count==index-1:
                new=Node(data)
                new.next=curr.next
                curr.next=new
                return
            curr=curr.next
            count+=1
        raise Exception ("Index not found in the linked list.")
        
    def insert_after(self,data,after):
        curr=self.head
        if self.head is None:
             raise Exception("Linked list is empty")
        while curr:
            if curr.data==after:
                new=Node(data)
                new.next=curr.next
                curr.next=new
                return
            curr=curr.next
        raise Exception ("Value not found in the linked list.")
        
    def insert_before(self,data,before):
        new=Node(data)
        if self.head is None:
            raise Exception("Linked list is empty")
        if before == self.head.data:
            new.next=self.head
            self.head=new
            return
        curr=self.head
        while curr.next:
            if curr.next.data == before:
                new.next=curr.next
                curr.next=new
                return
            curr=curr.next            
    
    def remove(self,index):
        if index==0:
            self.head=self.head.next
            return
        count=0
        currt=self.head
        while currt:
            if count==index-1:
                if currt.next is None:
                   raise Exception("Index not found")
                currt.next=currt.next.next
                return
                
            currt=currt.next
            count+=1
        raise Exception("Index not found")
        
    def delete(self,value):
        if self.head is None:
            raise Exception("Linked list is empty")
        if self.head.data==value:
            self.head=self.head.next
            return
        
        curr=self.head
        while curr.next:
            if curr.next.data==value:
                curr.next=curr.next.next
                return
            curr=curr.next

        raise Exception('Value not found')
    
    def clear(self):
        self.head=None
    def __str__(self):
        if self.head == None:
            return 'None'
        values=[]
        curr=self.head
        while curr:
            values.append(str(curr.data))
            curr=curr.next
        return ' --> '.join(values)+' --> None'
    
    def __len__(self):
        count=0
        curr=self.head
        while curr:
            count+=1
            curr=curr.next
        return count
    
