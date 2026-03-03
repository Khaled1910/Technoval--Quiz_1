stack=[]
def push(s,value):
    s.append(value)
    return s
def stack_pop(s):
    if isEmpty(s):
        return "Stack is Empty"
    s.pop()
    return s
def peek(s):
    if isEmpty(s):
        return "Stack is Empty"
    else: 
        return s[-1]

def size(s):
    return len(s)

def isEmpty(s):
    if len(s) == 0:
        return True
    else:
        return False
    
print(isEmpty(stack))
print(stack)
print(push(stack,8))
print(push(stack,10))
print(push(stack,2))
print(stack_pop(stack))
print(stack_pop(stack))
print(push(stack,7))
print(peek(stack))
print(stack_pop(stack))
print(stack_pop(stack))
print(peek(stack))
print(size(stack))
