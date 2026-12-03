# Python Learning Lab

A structured, hands-on repository for learning Python from fundamentals to practical problem-solving. Each module includes concise notes, runnable scripts, practice exercises, and key interview or review questions.

---

## Repository Structure


python-learning-lab/
├── 01_basics_and_io/
├── 02_operators_and_control_flow/
├── 03_data_structures/
├── 04_functions_and_modules/
├── 05_strings_and_file_handling/
├── 06_oop_and_exceptions/
├── 07_iterators_generators_and_decorators/
├── 08_standard_library_and_virtual_envs/
└── README.md


Learning Roadmap & Key Points
1. Python Basics & I/O
Dynamic typing, indentation rules, comments, and PEP 8 naming conventions

Primitive data types (int, float, str, bool, None) and type inspection (type())

Explicit type casting (int(), float(), str(), bool()) and truthiness rules

Console input with input() and formatted output using f-strings (f"{value:.2f}")

2. Operators & Control Flow
Arithmetic (+, -, *, /, //, %, **), comparison, logical (and, or, not), identity (is, is not), and membership (in, not in) operators

Conditional branching with if, elif, and else, plus ternary expressions

Iteration with for loops (range(), enumerate(), zip()) and while loops

Loop control statements (break, continue, else on loops) and comprehensions

3. Core Data Structures
Lists: Mutable ordered sequences; indexing, slicing, append(), extend(), insert(), pop(), sort(), and list comprehensions

Tuples: Immutable ordered sequences; tuple packing/unpacking and use as dictionary keys

Dictionaries: Key-value mappings; .get(), .items(), .keys(), .values(), .setdefault(), and dictionary comprehensions

Sets: Unordered collections of unique elements; set operations (union, intersection, difference, symmetric difference) and frozenset

4. Functions, Scope & Modules
Defining functions with def, default arguments, positional/keyword arguments, *args, and **kwargs

Return values, multiple return values (as tuples), and anonymous functions (lambda)

Variable scope and the LEGB rule (Local, Enclosing, Global, Built-in), global, and nonlocal

Organizing code into modules and packages, import patterns, and if __name__ == "__main__":

5. Strings & File Handling
String immutability, slicing, escaping, and common methods (.strip(), .split(), .join(), .replace(), .find(), .format())

Reading and writing text files safely using context managers (with open(...) as f:) and file modes ("r", "w", "a", "x", "b")

Working with structured formats such as json and csv

6. Object-Oriented Programming (OOP) & Exception Handling
Classes, instances, __init__, instance attributes vs. class attributes, and self

Encapsulation, inheritance (super()), method overriding, polymorphism, and special ("dunder") methods (__str__, __repr__, __len__)

Exception handling with try, except, else, finally, and raising custom exceptions (raise)

7. Iterators, Generators & Decorators
Iterables vs. iterators (iter(), next()) and the iterator protocol

Generators and yield for lazy evaluation and memory-efficient data streams

First-class functions, closures, and decorators (@functools.wraps) for logging, timing, or access control

8. Standard Library & Environment Management
Useful built-in modules: os, pathlib, sys, math, random, datetime, collections (Counter, defaultdict, deque), and itertools

Virtual environments (venv) and dependency management with pip and requirements.txt

Writing basic unit tests with unittest or pytest

Important Questions by Topic
1. Python Basics & I/O
What is the difference between mutable and immutable built-in types in Python?

How does input() return data, and why must you convert it before performing numeric calculations?

Which values evaluate to False in a boolean context in Python?

What is the difference between / (true division) and // (floor division), especially with negative numbers?

2. Operators & Control Flow
What is the difference between == (equality) and is (identity)? When can is produce unexpected results?

How does short-circuit evaluation work with and and or?

When does the else block attached to a for or while loop execute?

How do break and continue change loop execution?

3. Core Data Structures
When should you choose a tuple over a list, and when should you choose a set over a list?

What happens if you access a missing key with d[key] versus d.get(key, default)?

Why must dictionary keys and set elements be hashable?

How does a shallow copy (list.copy() or copy.copy()) differ from a deep copy (copy.deepcopy()) on nested structures?

4. Functions, Scope & Modules
Why is using a mutable object (such as a list or dict) as a default argument (def fn(items=[]):) a common pitfall?

What do *args and **kwargs collect, and in what order do parameters appear in a function signature?

Explain the LEGB lookup order for variable names.

Why do scripts use if __name__ == "__main__":?

5. Strings & File Handling
Since strings are immutable in Python, how do string methods like .replace() or .upper() work under the hood?

Why is with open(...) preferred over calling open() and close() manually?

What is the difference between opening a file in "w" mode and "a" mode?

How does json.dumps() / json.loads() differ from json.dump() / json.load()?

6. OOP & Exception Handling
What is the difference between a class attribute and an instance attribute?

How does super().__init__(...) work in inheritance?

What is the difference between __str__ and __repr__?

How do else and finally behave inside a try...except block when an exception is raised vs. when no exception occurs?

7. Iterators, Generators & Decorators
How does a generator function differ from a regular function that returns a list?

Why are generators well-suited for reading large files or streaming data?

What is a closure, and how does it relate to Python decorators?

Why is @functools.wraps(func) recommended when writing a decorator?

8. Standard Library & Environment Management
Why should you use virtual environments (venv) for Python projects?

What advantages does pathlib.Path offer over string concatenation or os.path?

Which classes in the collections module help with counting frequencies, grouping items, and fast FIFO/LIFO operations?

How do you export and install project dependencies using requirements.txt?
