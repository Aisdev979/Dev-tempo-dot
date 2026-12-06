Here is a clean, structured `README.md` that explains the purpose of the project, how the code works, the different set operations, and how to run the program.

Writing

# Set Operations in Python

## Overview

This project demonstrates how to perform common mathematical set operations using Python.

The `SetOperations` class provides methods for calculating the **union, intersection, difference, and symmetric difference** of two collections of integers.

It uses Python's built-in `set()` data structure to handle membership checks and remove duplicate values where necessary.

## Features

The program supports four fundamental set operations:

1. **Union** – Combines elements from both collections, removing duplicates.
2. **Intersection** – Returns elements that exist in both collections.
3. **Difference** – Returns elements that exist in the first collection but not in the second.
4. **Symmetric Difference** – Returns elements that exist in either collection, but not in both.

It also includes a `display_sets()` method that prints the original collections and the results of all four operations.

## Project Structure

text

```text
set-operations/
│
├── main.py
└── README.md
```

- `main.py` – Contains the `SetOperations` class and the program entry point.
- `README.md` – Provides project documentation and usage instructions.

## How It Works

### 1\. Initializing the Class

python

```python
def __init__(self, first_set: list[int], second_set: list[int]) -> None:
    self.first_set = first_set
    self.second_set = second_set
```

The constructor accepts two lists of integers and stores them as instance attributes.

These lists serve as the inputs for all subsequent operations.

### 2\. Union

python

```python
def get_union(self) -> list[int]:
    combined_elements = [*self.first_set, *self.second_set]
    return sorted(set(combined_elements))
```

Combines both lists using the unpacking operator (`*`), converts the combined elements into a set to remove duplicates, and sorts the result.

**Example:**

python

```python
[2, 3, 4, 5, 6]
[1, 2, 3, 4, 8, 9]
```

Result:

python

```python
[1, 2, 3, 4, 5, 6, 8, 9]
```

### 3\. Intersection

python

```python
def get_intersection(self) -> list[int]:
    in_second = set(self.second_set)
    return [number for number in self.first_set if number in in_second]
```

Finds elements that exist in both lists.

The second list is converted into a set to make membership checks more efficient.

**Example result:**

python

```python
[2, 3, 4]
```

### 4\. Difference

python

```python
def get_difference(self) -> list[int]:
    in_second = set(self.second_set)
    return [number for number in self.first_set if number not in in_second]
```

Returns elements that exist in the first list but do not appear in the second list.

**Example result:**

python

```python
[5, 6]
```

Note that this operation is directional: it calculates the difference of the first list relative to the second.

### 5\. Symmetric Difference

python

```python
def get_symmetric_difference(self) -> list[int]:
    in_first = set(self.first_set)
    in_second = set(self.second_set)

    not_in_second_set = [
        n for n in self.first_set if n not in in_second
    ]

    not_in_first_set = [
        n for n in self.second_set if n not in in_first
    ]

    return sorted([*not_in_second_set, *not_in_first_set])
```

Returns elements that appear in exactly one of the two lists.

It works by:

- Finding elements in the first list that are absent from the second.
- Finding elements in the second list that are absent from the first.
- Combining both results and sorting them.

**Example result:**

python

```python
[1, 5, 6, 8, 9]
```

### 6\. Displaying the Results

python

```python
def display_sets(self) -> None:
    print("First Set:", self.first_set)
    print("Second Set:", self.second_set)
    print("Union:", self.get_union())
    print("Intersection Set:", self.get_intersection())
    print("Difference Set:", self.get_difference())
    print("Symmetric Difference Set:", self.get_symmetric_difference())
```

This method calls all four operation methods and displays their results in the terminal.

## Requirements

- Python 3.9 or later.
- No external libraries are required.

## Installation and Usage

### 1\. Clone the Repository

bash

```bash
git clone <repository-url>
```

### 2\. Navigate to the Project Directory

bash

```bash
cd set-operations
```

### 3\. Run the Program

bash

```bash
python main.py
```

## Example

The program uses the following input:

python

```python
set_calculator = SetOperations(
    [2, 3, 4, 5, 6],
    [1, 2, 3, 4, 8, 9],
)

set_calculator.display_sets()
```

### Expected Output

text

```text
First Set: [2, 3, 4, 5, 6]
Second Set: [1, 2, 3, 4, 8, 9]
Union: [1, 2, 3, 4, 5, 6, 8, 9]
Intersection Set: [2, 3, 4]
Difference Set: [5, 6]
Symmetric Difference Set: [1, 5, 6, 8, 9]
```

## Key Python Concepts Demonstrated

This project provides practical examples of:

- **Object-Oriented Programming (OOP):** Using classes, constructors, instance attributes, and methods.
- **List Unpacking:** Combining lists using the `*` operator.
- **Python Sets:** Removing duplicates and performing efficient membership checks.
- **List Comprehensions:** Filtering elements based on conditions.
- **Type Hints:** Specifying expected input and return types.
- **Sorting:** Organizing operation results using `sorted()`.
- **Main Guard:** Using `if __name__ == "__main__":` to control program execution.

## Conclusion

This project demonstrates how fundamental mathematical set operations can be implemented using Python's built-in data structures and programming features.

It is a useful exercise for understanding OOP, list comprehensions, set membership, data manipulation, and algorithmic thinking.