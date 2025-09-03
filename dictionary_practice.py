# Dictionary basics: create, access, update, loop


def create_examples():
    """Show different ways to create dictionaries."""
    # Empty dictionary
    empty_dict = {}

    # With initial key-value pairs
    student = {
        "name": "Aarav",
        "age": 20,
        "branch": "CSE",
    }

    # From list of tuples
    pairs = [("a", 1), ("b", 2)]
    from_pairs = dict(pairs)

    # Using dict(...) with keyword args
    from_kwargs = dict(x=10, y=20)

    print("CREATE:")
    print("empty_dict:", empty_dict)
    print("student:", student)
    print("from_pairs:", from_pairs)
    print("from_kwargs:", from_kwargs)
    print()


def access_examples():
    """Access values safely and directly."""
    student = {"name": "Aarav", "age": 20, "branch": "CSE"}

    # Direct access (KeyError if missing)
    name = student["name"]

    # Safe access with default using get
    middle_name = student.get("middle_name", "(none)")

    # Check existence
    has_age = "age" in student

    print("ACCESS:")
    print("name:", name)
    print("middle_name (with default):", middle_name)
    print("has_age?:", has_age)

    # Nested access pattern
    profile = {"user": {"id": 101, "city": "Pune"}}
    city = profile.get("user", {}).get("city", "unknown")
    print("nested city:", city)
    print()


def update_examples():
    """Add, modify, and remove entries."""
    student = {"name": "Aarav", "age": 20, "branch": "CSE"}

    # Add a new key
    student["cgpa"] = 8.7

    # Update existing key
    student["age"] = 21

    # Bulk update
    student.update({"branch": "ECE", "city": "Delhi"})

    # setdefault: return value if exists, else set to default and return it
    fav_lang = student.setdefault("fav_lang", "Python")

    # Remove safely using pop with default
    removed = student.pop("unused", None)  # None => key not present

    # Delete a specific key (will error if missing)
    if "city" in student:
        del student["city"]

    print("UPDATE:")
    print("student after updates:", student)
    print("fav_lang via setdefault:", fav_lang)
    print("removed (should be None):", removed)
    print()


def loop_examples():
    """Loop through keys, values, and items."""
    scores = {"math": 92, "physics": 88, "chemistry": 95}

    print("LOOP:")
    # Keys
    for subject in scores:
        print("key:", subject)

    # Values
    for mark in scores.values():
        print("value:", mark)

    # Items (key, value pairs)
    for subject, mark in scores.items():
        print(f"{subject} -> {mark}")

    # Loop in sorted key order
    for subject in sorted(scores.keys()):
        print("sorted:", subject, scores[subject])

    print()


if __name__ == "__main__":
    create_examples()
    access_examples()
    update_examples()
    loop_examples()
