queue = []
def enqueue(q,value):
    q.append(value)
    return q
def dequeue(q):
    if isEmpty(q):
        return "Queue is Empty"
    else:
        q.pop(0)
        return q
def peek(q):
    if isEmpty(q):
        return "Queue is Empty"
    else:
        return q[0]

def isEmpty(q):
    if len(q) == 0:
        return True
    else:
        return False 
    
def size(q):
    return len(q)

print(isEmpty(queue))
print(enqueue(queue,8))
print(isEmpty(queue))
print(enqueue(queue,6))
print(enqueue(queue,7))
print(enqueue(queue,18))
print(dequeue(queue))
print(dequeue(queue))
print(size(queue))
print(peek(queue))