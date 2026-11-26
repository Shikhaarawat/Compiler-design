PRECEDENCE = {
    ("+"): 1,
    ("-"): 1,
    ("*"): 2,
    ("/"): 2,
    ("^"): 3,
}

RIGHT_ASSOC = {"^"}

def infix_to_postfix(tokens):
    output = []
    stack = []
    for tok in tokens:
        if tok.isalnum():
            output.append(tok)
        elif tok == "(":
            stack.append(tok)
        elif tok == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Mismatched parentheses")
            stack.pop()
        elif tok in PRECEDENCE:
            while stack and stack[-1] != "(" and stack[-1] in PRECEDENCE:
                top = stack[-1]
                if (tok not in RIGHT_ASSOC and PRECEDENCE[top] >= PRECEDENCE[tok]) or (
                    tok in RIGHT_ASSOC and PRECEDENCE[top] > PRECEDENCE[tok]
                ):
                    output.append(stack.pop())
                else:
                    break
            stack.append(tok)
        else:
            raise ValueError(f"Unknown token: {tok}")
    while stack:
        if stack[-1] in "()":
            raise ValueError("Mismatched parentheses")
        output.append(stack.pop())
    return output

def evaluate_postfix(postfix, values):
    stack = []
    for tok in postfix:
        if tok in values:
            stack.append(values[tok])
        else:
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            elif tok == "/":
                stack.append(a / b)
            elif tok == "^":
                stack.append(a ** b)
    return stack[0]

expr_tokens = ["a", "+", "b", "*", "c", "^", "2"]
vals = {"a": 2, "b": 3, "c": 4}
postfix = infix_to_postfix(expr_tokens)
print("Postfix:", " ".join(postfix))
print("Result:", evaluate_postfix(postfix, vals))
