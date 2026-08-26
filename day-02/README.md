# Day 02 — Variables, Types, and Type Hints

## Concept
Python is dynamically typed but not untyped.
Type hints let you annotate variables and functions with expected types.
They don't enforce at runtime but make your code self-documenting.

## Key Concepts

| Concept | Description |
|---------|-------------|
| type() | Returns the type of any variable at runtime |
| Type hints | Annotate variables and functions with expected types |
| Optional[str] | Function can return a string or None |
| List[str] | A list of strings |
| Dict[str, int] | A dict with string keys and int values |

## Key Takeaway
Use type() to inspect during debugging.
Add type hints to every function — especially in AI pipelines.
Optional is your best friend when data can be missing.

## How to Run
```bash
python3 main.py
```
