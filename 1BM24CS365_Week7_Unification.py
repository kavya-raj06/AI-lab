# Unification algorithm

def is_variable(x):
    return isinstance(x, str) and x.islower()


def substitute(x, subs):
    while is_variable(x) and x in subs:
        x = subs[x]
    return x


def unify(x, y, subs):
    x = substitute(x, subs)
    y = substitute(y, subs)

    if x == y:
        return subs

    if is_variable(x):
        subs[x] = y
        return subs

    if is_variable(y):
        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            subs = unify(a, b, subs)

            if subs is None:
                return None

        return subs

    return None


# Expressions
A = ("Eats", "x", "Apple")
B = ("Eats", "Riya", "y")

# Perform unification
result = unify(A, B, {})

if result is not None:
    print("Unification Successful")
    print("Substitutions:", result)

    # Apply substitutions
    unified = tuple(substitute(term, result) for term in A)
    print("Unified Expression:", unified)
else:
    print("Unification Failed")