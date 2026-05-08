# FUZZY SET OPERATIONS AND MAX-MIN COMPOSITION

# Define Fuzzy Sets
A = {'x1': 0.2, 'x2': 0.7, 'x3': 1.0}
B = {'x1': 0.5, 'x2': 0.4, 'x3': 0.9}

print("Fuzzy Set A =", A)
print("Fuzzy Set B =", B)

# ---------------------------------------------------
# UNION
# ---------------------------------------------------
def union(A, B):
    result = {}

    for x in A:
        result[x] = max(A[x], B[x])

    return result


# ---------------------------------------------------
# INTERSECTION
# ---------------------------------------------------
def intersection(A, B):
    result = {}

    for x in A:
        result[x] = min(A[x], B[x])

    return result


# ---------------------------------------------------
# COMPLEMENT
# ---------------------------------------------------
def complement(A):
    result = {}

    for x in A:
        result[x] = 1 - A[x]

    return result


# ---------------------------------------------------
# DIFFERENCE (A - B)
# ---------------------------------------------------
def difference(A, B):
    result = {}

    for x in A:
        result[x] = min(A[x], 1 - B[x])

    return result


# ---------------------------------------------------
# CARTESIAN PRODUCT
# ---------------------------------------------------
def cartesian_product(A, B):

    relation = {}

    for x in A:
        for y in B:

            relation[(x, y)] = min(A[x], B[y])

    return relation


# ---------------------------------------------------
# MAX-MIN COMPOSITION
# ---------------------------------------------------
def max_min_composition(R, S, X, Y, Z):

    composition = {}

    for x in X:
        for z in Z:

            values = []

            for y in Y:

                values.append(min(R[(x, y)], S[(y, z)]))

            composition[(x, z)] = max(values)

    return composition


# ---------------------------------------------------
# DISPLAY OPERATIONS
# ---------------------------------------------------
print("\nUnion of A and B:")
print(union(A, B))

print("\nIntersection of A and B:")
print(intersection(A, B))

print("\nComplement of A:")
print(complement(A))

print("\nDifference A - B:")
print(difference(A, B))


# ---------------------------------------------------
# CARTESIAN PRODUCT RELATION R
# ---------------------------------------------------
R = cartesian_product(A, B)

print("\nCartesian Product Relation R:")

for key, value in R.items():
    print(key, ":", value)


# ---------------------------------------------------
# SECOND FUZZY RELATION S
# ---------------------------------------------------

Y = ['y1', 'y2']
Z = ['z1', 'z2']

# Relation R between X and Y
R1 = {
    ('x1', 'y1'): 0.2,
    ('x1', 'y2'): 0.2,

    ('x2', 'y1'): 0.6,
    ('x2', 'y2'): 0.7,

    ('x3', 'y1'): 0.6,
    ('x3', 'y2'): 0.8
}

# Relation S between Y and Z
S = {
    ('y1', 'z1'): 0.5,
    ('y1', 'z2'): 0.7,

    ('y2', 'z1'): 0.6,
    ('y2', 'z2'): 0.4
}

# Sets
X = ['x1', 'x2', 'x3']

# ---------------------------------------------------
# MAX-MIN COMPOSITION
# ---------------------------------------------------
composition = max_min_composition(R1, S, X, Y, Z)

print("\nMax-Min Composition:")

for key, value in composition.items():
    print(key, ":", value)