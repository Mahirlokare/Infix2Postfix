def priority(op):
    if op == '(':
        return 0
    elif op in ('+', '-'):
        return 1
    elif op in ('*', '/'):
        return 2
    return 0

def infix_to_postfix(expression):
    stack = []
    postfix = ''
    
    for ch in expression:
        if ch.isalpha():  # Operand
            postfix += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            if stack and stack[-1] == '(':
                stack.pop()  # Remove '('
        else:  # Operator
            while stack and priority(ch) <= priority(stack[-1]):
                postfix += stack.pop()
            stack.append(ch)
    
    while stack:
        postfix += stack.pop()

    return postfix

# Example usage
expression = "a-b+c+d"
result = infix_to_postfix(expression)
print("Postfix expression:", result)
