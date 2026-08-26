# Day 02 - Variables, types, and type hints

# Basic types with type hints
name: str = "Alice"
age: int = 30
score: float = 95.5
is_active: bool = True
nothing = None

print(type(name))
print(type(age))
print(type(nothing))

# Dynamic typing — same variable, different types
x = 10
print(type(x))
x = "hello"
print(type(x))

# Type hints in functions
def process_score(score: float) -> str:
    if score >= 90:
        return "Excellent"
    elif score >= 70:
        return "Good"
    return "Needs improvement"

print(process_score(95.5))
print(process_score(75.0))

# Complex type hints — used everywhere in AI
from typing import List, Dict, Optional

def get_users(limit: int) -> List[str]:
    return ["Alice", "Bob", "Charlie"][:limit]

def find_user(user_id: int) -> Optional[str]:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)

print(get_users(2))
print(find_user(1))
print(find_user(99))
