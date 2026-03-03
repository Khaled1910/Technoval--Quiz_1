stack=[]
def push(s,value):
    s.append(value)
    return s
def pop_stack(s):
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

def is_valid(string):
    for i in string:
        if i in "({[":
            push(stack,i)
        else:
            if isEmpty(stack):
                return "invalid"
            elif i ==")" and peek(stack) != "(" or  i == "}" and peek(stack) != "{" or i == "]" and peek(stack) != "[" :
                return "invalid"
            
            pop_stack(stack)
    if isEmpty(stack):
        return "valid"
        



print(is_valid("()"))
print(is_valid("({)"))