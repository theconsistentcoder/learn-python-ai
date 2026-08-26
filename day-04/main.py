# Day 04 - Functions — default args, *args, **kwargs, lambda

# Default args — optional parameters with default values
def connect(host: str, port: int = 5432, timeout: int = 30) -> str:
    return f"Connecting to {host}:{port} with timeout {timeout}s"

print(connect("db.example.com"))
print(connect("db.example.com", port=3306))
print(connect("db.example.com", port=3306, timeout=60))

# *args — any number of positional arguments
def calculate_average(*scores: float) -> float:
    return sum(scores) / len(scores)

print(calculate_average(90, 85, 92, 78))
print(calculate_average(100, 95))

# **kwargs — any number of keyword arguments
def build_model_config(**kwargs) -> dict:
    defaults = {"temperature": 0.7, "max_tokens": 100}
    defaults.update(kwargs)
    return defaults

print(build_model_config(temperature=0.9))
print(build_model_config(temperature=0.5, max_tokens=200, model="gpt-4"))

# lambda — anonymous one-line function
scores = [85, 92, 78, 95, 88]
sorted_scores = sorted(scores, key=lambda x: x, reverse=True)
print(sorted_scores)

users = [{"name": "Alice", "score": 92}, {"name": "Bob", "score": 85}]
sorted_users = sorted(users, key=lambda u: u["score"], reverse=True)
print(sorted_users)
