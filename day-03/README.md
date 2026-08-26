# Day 03 — Lists, Tuples, Sets, Dicts — Python Collections

## Concept
Four built-in collections — each designed for a specific use case.
Using the wrong one means slower code and harder debugging.

## Four Collections

| Collection | Ordered | Mutable | Duplicates | Use Case |
|------------|---------|---------|------------|----------|
| list | Yes | Yes | Yes | Ordered mutable data |
| tuple | Yes | No | Yes | Immutable records |
| set | No | Yes | No | Unique values, fast lookups |
| dict | Yes (3.7+) | Yes | Keys: No | Key-value mapping |

## Key Takeaway
List for ordered mutable data.
Tuple for immutable records.
Set for unique values and O(1) lookups.
Dict for key-value mapping — use .get() for safe access.

## How to Run
```bash
python3 main.py
```
