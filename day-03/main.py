# Day 03 - Lists, tuples, sets, dicts — Python collections

# LIST — ordered, mutable, allows duplicates
scores = [95.5, 87.0, 92.3, 87.0]
scores.append(78.5)
scores.remove(87.0)
print(f"Scores: {scores}")
print(f"First: {scores[0]}, Last: {scores[-1]}")

# TUPLE — ordered, immutable
coordinates = (40.7128, -74.0060)
print(f"Coordinates: {coordinates}")

# SET — unordered, no duplicates, fast lookups
raw_tags = ["python", "ai", "python", "ml", "ai"]
unique_tags = set(raw_tags)
print(f"Unique tags: {unique_tags}")
print(f"python in tags: {'python' in unique_tags}")

# DICT — key-value pairs
user = {
    "username": "alice",
    "role": "developer",
    "score": 95.5
}
print(f"Username: {user['username']}")
print(f"Level: {user.get('level', 'unknown')}")

user["level"] = "senior"
for key, value in user.items():
    print(f"{key}: {value}")
