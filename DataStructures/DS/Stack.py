# Stack: Last in First out

stack = []
stack.append(20)
stack.append(13)
stack.append(17)
stack.append(21)

print(stack)

stack.pop()
print(stack)

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None   
        return self.items.pop()
    
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
       return len(self.items)

    def display(self):
        print("Stack Top-->Bottom: ", self.items[::-1]) 

s = Stack()
s.push(20)
s.push(30)
s.push(50)
s.display()

print("Top Item: ",s.peek())
print("Size: ",s.size())
print("Popped Item: ",s.pop())