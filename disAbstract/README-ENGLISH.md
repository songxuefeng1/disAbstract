disAbstract

image

image
disAbstract is a lightweight Python tool designed to parse and unfold nested function structures. It supports specifying the abstraction level for unfolding, making the logic of nested functions visually explicit.
Core Features
📊 Analyze Nested Levels: Automatically calculate the maximum unfoldable level of a function.
🔍 Layered Unfolding: Unfold nested functions to a specified level by replacing nested calls with their actual function bodies.
🎨 Code Formatting: Automatically format unfolded code to ensure syntax correctness and readability.
⚡ AST-Based Parsing: Works by analyzing Abstract Syntax Trees (AST) without executing the target code, ensuring safety and reliability.
Installation
Method 1: Local Installation (Recommended)
Clone or download the project code to your local machine.
Navigate to the project root directory (where setup.py is located) and run:
bash
运行
# Upgrade pip (optional)
pip install --upgrade pip -i https://mirrors.aliyun.com/pypi/simple/

# Install dependencies
pip install astor>=0.8.1 black>=23.0.0 setuptools>=60.0.0 -i https://mirrors.aliyun.com/pypi/simple/

# Install disAbstract
pip install .
Method 2: Install from Wheel Package
bash
运行
# Build the wheel package first
python setup.py bdist_wheel

# Install the generated wheel package (replace the version with your actual file)
pip install dist/disAbstract-0.1.0-py3-none-any.whl
Quick Start
Basic Example
python
运行
from disAbstract import unfold_function, get_function_nested_level

# Define a nested function
def outer_func(x):
    def inner1(y):
        def inner2(z):
            return x + y + z
        return inner2(x)
    return inner1(x)

# 1. Get the maximum nested level of the function
max_level = get_function_nested_level(outer_func)
print(f"Maximum nested level of the function: {max_level}")  # Output: 2

# 2. Unfold to level 1
unfolded_level1 = unfold_function(outer_func, level=1)
print("\n=== Unfolded to Level 1 ===")
print(unfolded_level1)

# 3. Unfold to level 2 (maximum level)
unfolded_level2 = unfold_function(outer_func, level=2)
print("\n=== Unfolded to Level 2 ===")
print(unfolded_level2)
Output
plaintext
Maximum nested level of the function: 2

=== Unfolded to Level 1 ===
def outer_func(x):
    def inner2(z):
        return x + x + z
    return inner2(x)

=== Unfolded to Level 2 ===
def outer_func(x):
    return x + x + x
API Documentation
1. unfold_function(func, level=1)
Unfolds a nested function to the specified level.
Parameter	Type	Description
func	function	The target function object to unfold.
level	int	The target unfolding level (must be ≥ 1 and ≤ the maximum nested level of the function).
Return Value: str - Formatted code string after unfolding.
Exceptions:
ValueError: Raised if the specified level is less than 1 or exceeds the maximum nested level of the function.
2. get_function_nested_level(func)
Gets the maximum nested level of a function.
Parameter	Type	Description
func	function	The target function object to analyze.
Return Value: int - Maximum nested level of the function (top-level function = 0, first-level nested = 1, etc.).
Notes
Compatible with Python 3.8 and above.
Currently only supports regular functions; class methods and static methods are not supported yet.
The unfolding process retains the core logic of the function but removes independent definitions of nested functions (replaces them with inline logic).
Closure variables are automatically preserved to ensure the unfolded code behaves consistently with the original function.
Frequently Asked Questions (FAQ)
Q1: Error: "Max nested level is X, cannot unfold to level Y"
A1: The specified unfolding level exceeds the actual nested level of the function. Use get_function_nested_level to retrieve the maximum level before specifying the target level.
Q2: Permission error during installation
A2: For Linux/Mac systems, add the --user parameter: pip install --user .; For Windows, run the command prompt as an administrator.
Q3: Slow download speed for dependencies
A3: Install dependencies using a domestic PyPI mirror:
bash
运行
pip install astor black setuptools -i https://mirrors.aliyun.com/pypi/simple/
Roadmap
 Support unfolding of class methods and static methods.
 Preserve function comments and docstrings.
 Add command-line tool support (disabstract --level 2 myfunc.py).
 Visualize function nesting structure (generate tree diagrams).
License
This project is licensed under the MIT License - see the LICENSE file for details.
Contribution Guide
Contributions via Issues and Pull Requests are welcome:
Fork this repository.
Create a feature branch (git checkout -b feature/xxx).
Commit your changes (git commit -m 'add xxx feature').
Push to the branch (git push origin feature/xxx).
Submit a Pull Request.