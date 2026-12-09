def show(title):
    print(f"\n=== {title} ===")
    for key, value in user_profile.items():
        print(f"{key} : {value}")

# 1. Original
user_profile = {
    "username": "princeray",
    "age": 22,
    "track": "backend dev",
    "skills": "Python",
    "level": "beginner"
}
show("Original Dictionary")

# 2. Add
user_profile["github_name"] = "princeray-dev"
user_profile["email"] = "mail2ray@gmail.com"
user_profile["location"] = "Benin City"
show("Added Dictionary")

# 3. Update
user_profile["level"] = "intermediate"
show("Updated Dictionary")

# 4. Delete
del user_profile["track"]
show("Deleted Dictionary")

# 5. Loop - already shown by def function
# 6. Get - so code don't crash'
print("\n=== Get ===")
print(user_profile.get("username"))
print(user_profile.get("phone", "Info Not Provided"))

# Bonus 1: Nested Dictionary
user_profile["socials"] = {
    "tiktok": "princeray",
    "email": "princeray123@gmail.com"
}
print("\n=== Nested Dictionary ===")
print("Github inside socials:", user_profile["socials"]["tiktok"])
show("Profile With Nested Dictionary")

# Bonus 2: User Input to Update
new_level = input("\nEnter your new level: ")
user_profile["level"] = new_level
show("Updated With User Input")
