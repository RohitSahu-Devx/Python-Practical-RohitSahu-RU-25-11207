# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 2 | Question: 2.3
"""Fault-tolerant scientific calculator with calculation history."""

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative real number is requested."""


def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0:
            raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    if operation == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")


def main():
    history = []
    operations = ["add", "subtract", "multiply", "divide", "power",
                  "sqrt", "log", "sin", "cos", "tan"]
    print("Operations:", ", ".join(operations))
    print("For sqrt/log/sin/cos/tan, only the first number is used.")

    while True:
        operation = input("\nOperation (or exit): ").strip().lower()
        if operation == "exit":
            break
        try:
            if operation not in operations:
                raise ValueError("Select a valid operation.")
            a = float(input("First number: "))
            b = None
            if operation in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Second number: "))
            result = calculate(operation, a, b)
            if isinstance(result, complex) or not math.isfinite(float(result)):
                raise OverflowError("Result is outside the supported finite range.")
        except ZeroDivisionError:
            print("Error: division by zero is not allowed.")
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except OverflowError as error:
            print("Overflow error:", error)
        except ValueError as error:
            print("Input/calculation error:", error)
        else:
            entry = f"{operation}({a}" + (f", {b}" if b is not None else "") + f") = {result}"
            history.append(entry)
            print("Result:", result)
        finally:
            print("Audit: calculation attempt completed.")

    print("\n--- VALID CALCULATION HISTORY ---")
    for item in history:
        print(item)
    print("Valid calculations:", len(history))


if __name__ == "__main__":
    main()
