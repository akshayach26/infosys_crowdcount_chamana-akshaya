A={1,2,3,4,5}
B={4,5,6,7,8}
print(A|B) # Union: {1, 2, 3, 4, 5, 6, 7, 8}
print(A&B) # Intersection: {4, 5}
print(A-B) # Difference: {1, 2, 3}
print(A^B) # Symmetric Difference: {1, 2, 3, 6, 7, 8}
print(A.issubset(B)) # False
print(A.issuperset(B)) # False
print(A.isdisjoint(B)) # False
