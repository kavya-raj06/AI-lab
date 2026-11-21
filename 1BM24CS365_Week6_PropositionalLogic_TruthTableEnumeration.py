from itertools import product

# All possible truth assignments for P, Q, R
symbols = ['P', 'Q', 'R']

# Knowledge Base
def KB(model):
    P = model['P']
    Q = model['Q']
    R = model['R']

    s1 = (not Q) or P       # Q -> P
    s2 = (not P) or (not Q) # P -> ~Q
    s3 = Q or R             # Q V R

    return s1 and s2 and s3


# Queries
def query1(model):
    return model['R']

def query2(model):
    return (not model['R']) or model['P']  # R -> P

def query3(model):
    return (not model['Q']) or model['R']  # Q -> R


queries = {
    "R": query1,
    "R -> P": query2,
    "Q -> R": query3
}

# Generate all models
models = []

for values in product([True, False], repeat=3):
    model = dict(zip(symbols, values))
    models.append(model)

# Print truth table
print("P Q R | Q->P | P->~Q | QvR | KB")

for m in models:
    P, Q, R = m['P'], m['Q'], m['R']

    s1 = (not Q) or P
    s2 = (not P) or (not Q)
    s3 = Q or R
    kb = s1 and s2 and s3

    print(
        int(P), int(Q), int(R), "|",
        int(s1), "   |",
        int(s2), "    |",
        int(s3), "  |",
        int(kb)
    )

# Check entailment
print("\nEntailment Results:")

for name, query in queries.items():
    entailed = True

    for m in models:
        if KB(m) and not query(m):
            entailed = False
            break

    print(f"KB entails {name}: {entailed}")