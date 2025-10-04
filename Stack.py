class Stack:
    def __init__(self):
        self.arr = []

    def push(self, x):
        self.arr.append(x)

    def pop(self):
        return self.arr.pop() if self.arr else None

    def peek(self):
        return self.arr[-1] if self.arr else None

    def is_empty(self):
        return len(self.arr) == 0

def precedence(op):
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    if op == '^':
        return 3
    return 0

def infix_to_postfix(expr):
    out = []
    s = Stack()
    i = 0
    while i < len(expr):
        ch = expr[i]
        if ch.isdigit():
            num = []
            while i < len(expr) and (expr[i].isdigit() or expr[i] == '.'):
                num.append(expr[i])
                i += 1
            out.append(''.join(num))
            continue
        if ch == '(':
            s.push(ch)
        elif ch == ')':
            while not s.is_empty() and s.peek() != '(':
                out.append(s.pop())
            s.pop()
        else:
            while not s.is_empty() and precedence(s.peek()) >= precedence(ch):
                if ch == '^' and s.peek() == '^':
                    break
                out.append(s.pop())
            s.push(ch)
        i += 1
    while not s.is_empty():
        out.append(s.pop())
    return out

def eval_postfix(tokens):
    s = Stack()
    for t in tokens:
        if t.replace('.','',1).isdigit():
            s.push(float(t))
        else:
            b = s.pop()
            a = s.pop()
            if t == '+':
                s.push(a+b)
            elif t == '-':
                s.push(a-b)
            elif t == '*':
                s.push(a*b)
            elif t == '/':
                s.push(a/b)
            elif t == '^':
                s.push(a**b)
    return s.pop()

def main():
    expr = "3+4*2/(1-5)^2^3"
    tokens = infix_to_postfix(expr)
    print("Postfix", tokens)
    print("Evaluated", eval_postfix(tokens))

if __name__ == "__main__":
    main()
