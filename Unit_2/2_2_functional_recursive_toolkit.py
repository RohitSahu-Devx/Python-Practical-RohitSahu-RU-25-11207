# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 2 | Question: 2.2
"""Recursive functions, argument styles, scope and functional pipeline."""

operations = 0


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)


def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"


def track_operation():
    global operations
    operations += 1
    return operations


def pipeline(numbers):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared


def main():
    while True:
        print("\n--- FUNCTIONAL DATA PIPELINE ---")
        print("1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Arguments and scope demonstration")
        print("6. Lambda / filter / map pipeline")
        print("0. Exit")
        choice = input("Choice: ").strip()

        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("Number of terms: "))
                if not 0 <= n <= 30:
                    raise ValueError("Enter a value from 0 to 30.")
                print([fibonacci(i) for i in range(n)])
                print("Operations:", track_operation())
            elif choice == "2":
                n = int(input("Enter a non-negative integer: "))
                print("Factorial:", factorial(n))
                print("Operations:", track_operation())
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
                print("Operations:", track_operation())
            elif choice == "4":
                values = sorted(map(int, input("Enter integers: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values)
                print("Index:", binary_search(values, target))
                print("Operations:", track_operation())
            elif choice == "5":
                print(greet())
                print(greet(message="Good morning", name="Rohit"))  # keyword arguments
                print("Default and keyword arguments demonstrated.")
                print("Global operation counter:", operations)
                print("Operations:", track_operation())
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean, evens, discounted, squared = pipeline(values)
                print("Non-negative values:", clean)
                print("Even values:", evens)
                print("10% discounted values:", discounted)
                print("Squared values:", squared)
                print("Operations:", track_operation())
            else:
                print("Choose a listed option.")
        except (ValueError, RecursionError) as error:
            print("Input/processing error:", error)


if __name__ == "__main__":
    main()
