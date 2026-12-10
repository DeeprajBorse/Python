# Queue: First In First Out
# Enqueue: .append('Value')    -- O(1)
# Dequeue: .pop(0)             -- O(n)
# Double Ended Queue:
# .popleft()                   -- O(1)

name = ["Dhruv", "Sasha", "Remo", "Ram", "Shyam"]

name.append("David") # -- O(1)
print(name)

name.pop(0)      # O(n)
print(name)

from collections import deque

name = deque()

name.append("Dhruv")
name.append("Sasha")
name.append("Remo")
name.append("Ram")

print(name)
print("Popped Item: ",name.popleft())       # O(1)

class Queue:
    def __init__(self):
        self.items = deque()

    def push(self, item):
        return self.items.append(item)

    def remove(self):
        if self.is_empty():
            return None
        return self.items.popleft()

    def peek(self):
        if(self.is_empty()):
            return None
        return self.items[0]

    def is_empty(self):
            return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return print("Queue: ", self.items)  


q = Queue()
q.push(20)        
q.push(29)        
q.push(21)        
q.push(12)

q.display()
print("Removed Item: ",q.remove())
q.display()

# Priority Queue

import heapq

persons = []

heapq.heappush(persons, (4, "MLA"))
heapq.heappush(persons, (2, "CM"))
heapq.heappush(persons, (3, "MP"))
heapq.heappush(persons, (1, "PM"))

print(persons)
print("Status High1:", heapq.heappop(persons))
print("Status High2:", heapq.heappop(persons))
print("Status High3:", heapq.heappop(persons))
print("Status High4:", heapq.heappop(persons))