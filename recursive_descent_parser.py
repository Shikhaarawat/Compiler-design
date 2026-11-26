class RecursiveDescentParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def match(self, expected):
        if self.current() == expected:
            self.pos += 1
            return True
        return False

    def parse(self):
        if self.E() and self.current() is None:
            return True
        return False

    def E(self):
        if self.T():
            return self.E_prime()
        return False

    def E_prime(self):
        if self.match("+"):
            if self.T():
                return self.E_prime()
            return False
        return True

    def T(self):
        if self.F():
            return self.T_prime()
        return False

    def T_prime(self):
        if self.match("*"):
            if self.F():
                return self.T_prime()
            return False
        return True

    def F(self):
        if self.match("("):
            if self.E() and self.match(")"):
                return True
            return False
        if self.match("id"):
            return True
        return False

def tokenize_expr(expr):
    tokens = []
    i = 0
    expr = expr.replace(" ", "")
    while i < len(expr):
        if expr[i:i+2] == "id":
            tokens.append("id")
            i += 2
        elif expr[i] in "+*()":
            tokens.append(expr[i])
            i += 1
        else:
            raise ValueError(f"Invalid symbol: {expr[i]}")
    return tokens

for test_expr in ["id + id * id", "(id + id) * id", "id + * id"]:
    parser = RecursiveDescentParser(tokenize_expr(test_expr))
    print(test_expr, "--> Valid" if parser.parse() else "--> Invalid")
          
