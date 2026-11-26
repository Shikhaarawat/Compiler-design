from collections import defaultdict

def compute_first_and_follow(grammar, start_symbol):
    non_terminals = set(grammar.keys())
    first = defaultdict(set)
    follow = defaultdict(set)
    follow[start_symbol].add("$")

    changed = True
    while changed:
        changed = False
        for nt, productions in grammar.items():
            for prod in productions:
                if prod == ["eps"]:
                    if "eps" not in first[nt]:
                        first[nt].add("eps")
                        changed = True
                    continue
                nullable_prefix = True
                for sym in prod:
                    if sym not in non_terminals:
                        if sym not in first[nt]:
                            first[nt].add(sym)
                            changed = True
                        nullable_prefix = False
                        break
                    else:
                        for f in first[sym]:
                            if f != "eps" and f not in first[nt]:
                                first[nt].add(f)
                                changed = True
                        if "eps" not in first[sym]:
                            nullable_prefix = False
                            break
                if nullable_prefix:
                    if "eps" not in first[nt]:
                        first[nt].add("eps")
                        changed = True

    changed = True
    while changed:
        changed = False
        for nt, productions in grammar.items():
            for prod in productions:
                for i, sym in enumerate(prod):
                    if sym in non_terminals:
                        beta = prod[i + 1:]
                        first_beta = set()
                        beta_nullable = True
                        for b in beta:
                            if b not in non_terminals:
                                first_beta.add(b)
                                beta_nullable = False
                                break
                            else:
                                first_beta.update(x for x in first[b] if x != "eps")
                                if "eps" not in first[b]:
                                    beta_nullable = False
                                    break
                        for item in first_beta:
                            if item not in follow[sym]:
                                follow[sym].add(item)
                                changed = True
                        if beta_nullable or not beta:
                            for item in follow[nt]:
                                if item not in follow[sym]:
                                    follow[sym].add(item)
                                    changed = True

    return first, follow

grammar = {
    "E": [["T", "E'"]],
    "E'": [["+", "T", "E'"], ["eps"]],
    "T": [["F", "T'"]],
    "T'": [["*", "F", "T'"], ["eps"]],
    "F": [["(", "E", ")"], ["id"]],
}

first, follow = compute_first_and_follow(grammar, "E")

print("FIRST sets:")
for nt in grammar:
    print(f"  FIRST({nt}) = {sorted(first[nt])}")

print("\nFOLLOW sets:")
for nt in grammar:
    print(f"  FOLLOW({nt}) = {sorted(follow[nt])}")
  
