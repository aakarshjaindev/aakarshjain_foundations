# dictionary_practice.py

# 1. Create a dictionary
student = {
    "name": "Aakarsh",
    "age": 25,
    "course": "Python"
}

# 2. Access a value
print("Name:", student["name"])

# 3. Update a value
student["age"] = 26
print("Updated Age:", student["age"])

# 4. Add a value
student["city"] = "Panipat"
print("Added City:", student["city"])

# 5. Loop through it
print("\nAll key-value pairs:")
for key, value in student.items():
    print(f"{key}: {value}")
