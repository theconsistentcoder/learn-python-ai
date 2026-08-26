# Day 01 - Python vs Java/JS — syntax that will shock you

# No type declarations — just assign and go
name = "Alice"
age = 30
is_developer = True

# f-strings — embed variables directly in the string
# Java: "Name: " + name + ", Age: " + age
# Python: clean, readable, no concatenation
print(f"Name: {name}, Age: {age}, Developer: {is_developer}")

# No curly braces — indentation defines the block
# Java: for(int i = 0; i < 5; i++) { System.out.println(i); }
for i in range(5):
    print(i)

# Functions — no public, no static, no return type
# Java: public static String greet(String name) { return "Hello " + name; }
def greet(name):
    return f"Hello {name}"

print(greet("Alice"))

# Functions are first-class objects — pass them around
def run(func, value):
    return func(value)

print(run(greet, "Bob"))
