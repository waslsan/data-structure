#کلاس استک
class stack():
    def __init__(self,limit=100):
        self.st=[]
        self.lim=limit
    def push (self,x):
        if len (self.st)>=self.lim:
            print("stack is full")
            return -1
        self.st.append(x)
    def pop(self):
        if len(self.st)==0:
            print("stack is empty")
            return -1
        self.st.pop()
    def peek(self):
        if len(self.st)==0:
            print("stack is empty")
            return -1
        return self.st[-1]            

#کلاس صف
class Queue:
    def __init__(self,max):
        self.list = [None]*max
        self.front= -1
        self.rear= -1
    def insert (self,x):
        if self.rear>= len(self.list)-1:
            print("Queue is full")
            return
        if self.front == -1:
            self.front +=1
            self.rear +=1
            self.list[self.rear]=x
            return
        self.rear +=1    
        self.list[self.rear]=x
    def delete (self):   
        if self.front == -1:
            print("Queue is empty")
            return
        if self.rear == self.front:
            k=self.list[self.front]
            self.front= -1
            self.rear = -1
            return k
        k=self.list[self.front]
        self.front += 1
        return k  
    
#کلاس صف حلقوی   
class cQueue ():
    def __init__(self,max):
        self.list=[None]*max
        self.front= -1
        self.rear= -1
    def insert (self,x):
        if (self.rear+1)%len (self.list)==self.front:
            print("Queue id full")
            return
        if self.front == -1:
            self.front= 0
            self.rear= 0  
            self.list[self.rear]=x
            return
        self.rear = (self.rear+1)%len(self.list)  
        self.list[self.rear]=x
    def delete (self):
        if self.front == -1:
            print("Queue is empty")
            return
        if self.front==self.rear:
            k=self.list[self.front]
            self.front=-1
            self.rear=-1
            return k
        k=self.list[self.front]
        self.front=(self.front+1)%len(self.list)  

    def is_full (self):
        return(self.rear+1)%len(self.list)==self.front
    def is_empty(self):
        return(self.front == -1)
    def show_valid (self):
        if self.front == -1:
            print("Queue is empty")
            return
        i=self.front
        print(self.list[i])
        while i != self.rear:
            i=(i+1)%len(self.list)
            print(self.list[i])
    def show_invalid(self):
        if self.front==-1:
            for i in range(len(self.list)):
                print(self.list[i])
                return
            i=(self.rear+1)%len(self.list)
            while i != self.front:
                print(self.list[i])
                i=(i+1)%len(self.list)
    def find (self,x):
        if self.is_empty():
            return
        i = self.front
        if self.list[i]==x:
            return i
        while i != self.rear:
            i=(i+1)%len(self.list)
            if self.list[i]==x:
                return i
    def replace(self,x,y):
        if self.is_empty():
            return
        i = self.front
        if self.list[i]==x:
            self.list[i]=y
        while i != self.rear:
            i=(i+1)%len(self.list)
            if self.list[i]==x:
                self.list[i]=y
                                
#لیست پیوندی یک طرفه   
class node ():
    def __init__(self,d):
        self.data=d 
        self.next=None

class linked_list():   
    def __init__(self):
        self.head=None
    def insert_first(self,x):
        if self.head == None:
            self.head=node(x)   
            return
        a=node(x)
        a.next=self.head
        self.head=a
    def insert_last(self,x):
        if self.head==None:
            self.head=node(x)
            return
        a=node(x)
        c=self.head
        while c.next:
            c=c.next
        c.next=a
    def insert_after(self,x,y):
        if self.head == None:
            print("list is empty")
            return
        c=self.head
        while c:
            if c.data==x:
                a=node(y)
                a.next=c.next
                c.next=a
                return
            c=c.next
        print("not found")
    def insert_before(self,x,y):
        if self.head==None:
            print("list is empty")
            return
        if self.head.data==x:
            self.insert_first(y)
            return
        c=self.head
        while c.next:
            if c.next.data == x:
                a=node(y)
                a.next=c.next
                c.next=a
                return
            c=c.next
        print("not found")
    def del_first (self):
        if self.head==None:
            print("error 0")
            return
        c=self.head
        self.head=c.next
        del c
    def del_last(self):
        if self.head == None:
            print("error 0")
            return
        if self.head.next == None:
            self.del_first()
            return
        c=self.head
        while c.next.next:
            c=c.next
        del c.next
        c.next=None
    def del_after(self,x):
        if self.head==None:
            print("error 0")
            return
        if self.head.next == None:
            print("error 1")
            return
        c=self.head
        while c.next.next:
            if c.data == x:
                a=c.next
                c.next = a.next
                del a
                return
            c=c.next
        print("not found") 
    def del_before (self,x):
        if self.head == None:
            print("error 0")
            return
        if self.head.data == x:
            print("error 1")
            return
        if self.head.next == None:
            print("error 2")
            return
        if self.head.next.data==x:
            self.del_first()
            return
        if self.head.next.data == None:
            print("error 3")
            return
        c=self.head
        while c.next.next.next :
            if c.next.next.data == x:
                a=c.next
                c.next=a.next
                del a
                return
            c=c.next
        print("not found")
    def del_x (self,x):
        if self.head == None:
            print("error 0")
            return
        if self.head.data==x:
            self.del_first()
            return
        c=self.head
        while c.next:
            if c.next.data==x:
                a=c.next
                c.next=a.next
                del a
                return
            c=c.next
        print ("not found")  

#لیست پیوندی دو طرفه        
class dnode():
    def __init__(self,x):
        self.data=x
        self.next=None
        self.back=None
class dlinked_list():
    def __init__(self):
        self.head=None
    def insert_first(self,x):
        if self.head==None:
            self.head=dnode(x)
            return
        a=dnode(x)
        a.next=self.head
        self.head=a
        a.next.back=a
    def insert_last(self,x):
        if self.head is None:
            self.head=dnode(x)
            return
        c=self.head
        while c.next:
            c=c.next
        a=dnode(x)
        c.next=a
        a.back=c
    def insert_after(self,x,y):
        if self.head is None:
            print("error 0")
            return
        c=self.head
        while c:
            if c.data==x:
                if c.next is None:
                    self.insert_last(y)
                    return
                a=dnode(y)
                a.next=c.next
                c.next=a
                a.next.back=a
                a.back=c
                return
            c=c.next
        print("not found")
    def insert_before(self,x,y):
        if self.head is None:
            print("error 0")
            return
        c=c.next
        while c:
            if c.data==x:
                if c.back is None:
                    self.insert_first(y)
                    return
                a=dnode(y)
                a.next=c
                c.back.next=a
                a.back=c.back
                c.back=a
                return
            c=c.next
        print ("not found")
    def del_first(self):
        if self.head is None:
            print("error 0")
            return
        c=self.head
        self.head=c.next
        del c
        if self.head:
            self.head.back=None
    def del_last(self):
        if self.head is None:
            print("error 0")
            return
        c=self.head
        while c.next:
            c=c.next
            if c.back is None:
                self.del_first()
                return
            c.back.next=None
            del c
    def del_befor(self,x):
        if self.head is None:
            print("error 0")
            return
        if self.head.data==x:
            print("error x")
            return
        c=self.head
        while c:
            if c.data==x:
                a=c.back
                c.back=a.back
                if a.back:
                    a.back.next=c
                del a
                return
            c=c.next
        print("x not found")   
    def del_after(self,x):
        if self.head is None:
            print("error 0")
            return
        c=self.head
        while c:
            if c.data==x:
                if c.next:
                    a=c.next
                    c.next=a.next
                    del a
                    return
                print("error 1")
                return
            c=c.next
        print("not found")
    def del_x(self,x):
        if self.head is None:
            print("error 0")
            return
        if self.head.data==x:
            self.del_first()
            return
        c=self.head
        while c:
            if c.data==x:
                if c.next is None:
                    self.del_last()
                    return
                c.back.next=c.next
                c.next.back=c.back
                del c
                return
            c=c.next
        print("not found")
    def del_all(self):
        while self.head:
            self.del_first()                                             
               




#درخت
class Node():
    def __init__(self,data):
        self.data=data
        self.Lchild=None
        self.Rchild=None
def ino (root):
    if root is None:
      return 
    ino(root.Lchild)    
    print(root.data)
    ino(root.Rchild)

def pre(root):
    if root is None:
        return
    print(root.data)
    pre(root.Lchild)
    pre(root.Rchild)

def post(root):
    if root is None:
        return
    post(root.Lchild)
    post(root.Rchild)
    print(root.data)        

def count (root):
    if root is None:
        return 0
    if root.Lchild is None and root.Rchild is None:
        return 1
    return count(root.Lchild)+count(root.Rchild)  

def count_one (root):
    if root is None:
        return 0
    if root.Lchild is None and root.Rchild is not None:
        return 1+count_one(root.Rchild)
    if root.Lchild is not None and root.Rchild is None:
        return 1+count_one(root.Lchild)
    return count_one(root.Lchild)+count_one(root.Rchild)

def count_two(root):
    if root is None:
        return 0
    if root.Lchild is not None and root.Rchild is None:
        return count_two (root.Lchild)
    if root.Lchild is None and root.Rchild is not None:
        return count_two(root.Rchild)
    if root.Lchild is not None and root.Rchild is not None:
        return count_two(root.Lchild)+count_two(root.Rchild)+1
    return 0

def sum_tree(root):
    if root is None:
        return 0
    if root.Lchild is not None and root.Rchild is None:
        return sum_tree(root.Lchild)+root.data
    if root.Lchild is None and root.Rchild is not None:
        return sum_tree(root.Rchild)+root.data
    return sum_tree(root.Lchild)+sum_tree(root.Rchild)+root.data

def search(root,t):
    if root is None:
        return False
    if root.data==t:
        return True
    return search(root.Lchild,t) or search(root.Rchild,t)

def max_t (root):
    if root is None:
        return float('-inf')
    return max(max_t(root.Lchild),max_t(root.Rchild),root.data)

def min_t(root):
    if root is None:
        return float('inf')
    return min(min_t(root.Lchild), min_t(root.Rchild),root.data)
                                           
#گراف

def BFS(graph , start):
    queue = [start]
    visited = {start}
    while queue:
        vertex = queue.pop(0)
        for ne in graph[vertex]:
            visited.add(ne)
            queue.append(ne)


    return visited

def DFS(graph , start , visited):
    visited[start] = True
    for ne in graph[start]:
        if not visited[ne]:
            DFS(graph , ne , visited)

def sort1(A):
    B = [] *len(A)
    for i in range(len(A)):
        for j in range(1 , len(A)):
            if A[j] < min:
                min = A[j]
                k = j
        B[i] = min
        A[k] = float("inf")
    return B 

def Bubble(A):
    for i in range(len(A)-1):
        for j in range(len(A)-1):
            if A[j] > A[j+1]:
                A[j], A[j+1] = A[j+1] , A[j]                       

# توابع بازگشتی     
def calc_fac(n):
    pass
    if n == 1:
        return 1
    else:
        return n * calc_fac(n-1)


def fibo(n):
    if n < 2:
        return n

    else:
        return fibo(n-1) + fibo(n-2)


def sum_num(a, b):
    if b == 0:
        return a
    else:
        return sum_num(a, b-1) + 1
    
def multi_num(a, b):
    if b == 0:
        return 0
    else:
        return multi_num(a, b-1) + a


def divi(a, b):
    if a < b:
        return 0
    else:
        return divi(a-b, b)+1
    
        



        