
# Ebele's Match 1
# GitHub handle: ebele-4-reason

# creating a function to receive sets from the user
def create_set(set_name):
    elements = input(f"Enter elements for {set_name}: ")
    return set(elements.replace(",", " ").split())


# creating three sets using the function
first_set = create_set("First Set")
second_set = create_set("Second Set")
third_set = create_set("Third Set")

# Challenge requirement met: I made more than two sets

# using the union operator to determine the union of the sets
result = first_set | second_set | third_set
print(f"Union of the sets: {result}")
print()

# using the intersection operator to determine the intersection of the sets
intersection = first_set & second_set & third_set
print(f"Intersection of the sets: {intersection}")
print()

# difference between the three sets
difference = first_set - second_set - third_set
print(f"Difference of the sets: {difference}")
print()

# using the symmetric difference operator
sym_dif = first_set ^ second_set ^ third_set
print(f"Symmetric Difference: {sym_dif}")
print()

# using membership operators to check if an element exists in each set
element = input("Enter an element to check: ")

print(f"{element} in first_set: {element in first_set}")
print(f"{element} in second_set: {element in second_set}")
print(f"{element} in third_set: {element in third_set}")

# Challenge Completed
