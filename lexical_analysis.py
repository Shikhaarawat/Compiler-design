import re

TOKEN_SPEC = [
    ("KEYWORD", r"\b(if|else|while|for|int|float|return)\b"),
    ("ID", r"\b[A-Za-z_][A-Za-z0-9_]*\b"),
    ("NUMBER", r"\b\d+(\.\d+)?\b"),
    ("OP", r"==|!=|<=|>=|[+\-*/=<>]"),
    ("SYMBOL", r"[(){};,]"),
    ("SKIP", r"[ \t\n]+"),
    ("MISMATCH", r"."),
]

def tokenize(code):
    pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)
    tokens = []
    for match in re.finditer(pattern, code):
        kind = match.lastgroup
        lexeme = match.group()
        if kind == "SKIP":
            continue
        elif kind == "MISMATCH":
            raise SyntaxError(f"Unexpected character: {lexeme}")
        else:
            tokens.append((kind, lexeme))
    return tokens

sample_code = """
int main() {
    int x = 10;
    if (x >= 5) {
        x = x + 1;
    }
    return x;
}
"""

for tok in tokenize(sample_code):
    print(tok)
                             
