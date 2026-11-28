brew install uv # Once per Mac
uv init my_app
cd my_app
uv add --dev pytest

uv run src/ace_coding_pattern_py/**init**.py # Python reads the file and defines main. Nothing calls it, so nothing prints.
uv run ace-coding-pattern-py # The command is configured to call main(), so the greeting prints.
uv run pytest # Pytest finds and calls test_main_prints_greeting(). Your test then calls main().

uv run pytest tests/ # All tests in the folder
uv run pytest tests/test_main.py # One file
uv run pytest tests/test_main.py::test_main_prints_greeting # One test

How **init**.py, main(), and pytest work in this project
In this project, src/ace_coding_pattern_py/**init**.py defines a function named main:
def main() -> None:
print("Hello from ace-coding-pattern-py!")
def main() defines the function. main() calls it. Python gives the name main no special behavior by itself.
Command What happens
uv run src/ace_coding_pattern_py/**init**.py Python runs the file and defines main. Nothing calls the function, so nothing prints.
uv run ace-coding-pattern-py The configured command calls main(), which prints the greeting.
uv run pytest pytest finds and calls test_main_prints_greeting(). The test then calls main().

Why the app can call main() from a file named **init**.py
main is the function name. **init**.py is the file where the function is defined. The two names serve different purposes.

This entry in pyproject.toml connects the terminal command to the function:
[project.scripts]
ace-coding-pattern-py = "ace_coding_pattern_py:main"
Read ace_coding_pattern_py:main as “import the package ace_coding_pattern_py, then call its main function.” Importing the package runs its **init**.py, which makes main available.
How the test calls the same function
In tests/test_main.py, the import and the call are explicit:
from ace_coding_pattern_py import main # Makes the function available here

def test_main_prints_greeting(capsys):
main() # Calls the function
assert capsys.readouterr().out.strip() == "Hello from ace-coding-pattern-py!"
If you remove the main() line from the test, the import still succeeds. The assertion fails because the function never ran, so there is no printed greeting to compare.


## Topics to Cover
1. Math
2. Bitwise
3. Strings
4. Conditions - if, elif, else, switch
5. For, foreach, while
6. Arrays 1D, 2D, 3D
7. Overloading
8. Encapsulation, Abstraction, Inheritance, Polymorphism (Compile time and run time)
9. Methods
10. Constructors
11. Access Modifiers
12. Interfaces
13. Static, member, local
14. Final
15. Multithreading and locks
16. Enums and Generics
17. Try catch
18. Autoboxing