def simplify_statement(stmt):
    parts = stmt.replace(" ", "").split("=")
    if len(parts) != 2:
        return stmt
    lhs, rhs = parts
    tokens = rhs.split("+")
    new_add_terms = []
    for t in tokens:
        sub_parts = t.split("*")
        if len(sub_parts) == 2:
            a, b = sub_parts
            if b == "1" and a == lhs:
                new_add_terms.append(a)
            elif a == "1" and b == lhs:
                new_add_terms.append(b)
            else:
                new_add_terms.append(t)
        else:
            new_add_terms.append(t)
    final_terms = []
    for term in new_add_terms:
        if term == "0":
            continue
        final_terms.append(term)
    if not final_terms:
        simplified_rhs = "0"
    else:
        simplified_rhs = "+".join(final_terms)
    if simplified_rhs == f"{lhs}+0" or simplified_rhs == f"0+{lhs}":
        simplified_rhs = lhs
    return f"{lhs} = {simplified_rhs}"

stmts = [
    "A = A + 0",
    "A = A * 1",
    "B = B * 1 + 0",
    "C = A + B + 0",
    "D = D * 1 * 1"
]

for s in stmts:
    print(s, "-->", simplify_statement(s))
      
