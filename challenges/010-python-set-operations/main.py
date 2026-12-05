# Python Set Operations
# Demonstrating four fundamental set operations.

# Create two sets of students enrolled in different courses.
python_students = {"Joshua", "David", "Sarah", "Michael", "Grace"}
web_students = {"Sarah", "Michael", "Daniel", "Esther", "Grace"}

# 1. Union: combines all unique elements from both sets.
union_result = python_students | web_students

# 2. Intersection: finds elements common to both sets.
intersection_result = python_students & web_students

# 3. Difference: finds elements in Python but not in Web Development.
difference_result = python_students - web_students

# 4. Symmetric Difference: finds elements in either set, but not both.
symmetric_difference_result = python_students ^ web_students

# Display the original sets and operation results.
print("PYTHON SET OPERATIONS")
print("=" * 35)

print("\nPython Students:", sorted(python_students))
print("Web Students:", sorted(web_students))

print("\n1. UNION")
print(sorted(union_result))

print("\n2. INTERSECTION")
print(sorted(intersection_result))

print("\n3. DIFFERENCE")
print(sorted(difference_result))

print("\n4. SYMMETRIC DIFFERENCE")
print(sorted(symmetric_difference_result))
