'''Implement Union, Intersection, Complement and Difference operations on fuzzy sets. Also create 
fuzzy relations by Cartesian product of any two fuzzy sets and perform max-min composition on any 
two fuzzy relations.'''
# Fuzzy Sets
A = [0.2, 0.5, 0.7, 1.0]
B = [0.3, 0.6, 0.8, 0.4]

print("Fuzzy Set A =", A)
print("Fuzzy Set B =", B)

# Union (Max)
union = []
for i in range(len(A)):
    union.append(max(A[i], B[i]))

print("\nUnion of A and B =", union)

# Intersection (Min)
intersection = []
for i in range(len(A)):
    intersection.append(min(A[i], B[i]))

print("Intersection of A and B =", intersection)

# Complement of A
complement_A = []
for i in range(len(A)):
    complement_A.append(1 - A[i])

print("Complement of A =", complement_A)

# Difference A - B
difference = []
for i in range(len(A)):
    difference.append(min(A[i], 1 - B[i]))

print("Difference A - B =", difference)

# Cartesian Product
print("\nCartesian Product Relation:")
relation = []

for i in range(len(A)):
    row = []
    for j in range(len(B)):
        row.append(min(A[i], B[j]))
    relation.append(row)

for row in relation:
    print(row)