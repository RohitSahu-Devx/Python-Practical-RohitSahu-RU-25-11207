# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 1 | Question: 1.1
"""Menu-driven number theory and numeric pattern program."""

import math


def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    return n >= 0 and sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    value = str(n)
    return value == value[::-1]


def main():
    while True:
        print("\n--- NUMBER THEORY & PATTERN SUITE ---")
        print("1. Prime check and prime factors")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option (placeholder)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if not choice.isdigit():
            print("Invalid choice. Enter a number.")
            continue

        choice = int(choice)
        if choice == 0:
            print("Program closed.")
            break
        elif choice == 1:
            try:
                n = int(input("Enter a positive integer: "))
                if n < 1:
                    raise ValueError
            except ValueError:
                print("Please enter a valid positive integer.")
                continue
            print("Prime:", is_prime(n))
            print("Prime factors:", prime_factors(n))
        elif choice == 2:
            try:
                n = int(input("Enter a non-negative integer: "))
                if n < 0:
                    raise ValueError
            except ValueError:
                print("Please enter a valid non-negative integer.")
                continue
            print("Armstrong number:", is_armstrong(n))
            print("Palindrome:", is_palindrome(n))
        elif choice == 3:
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
            except ValueError:
                print("Invalid integer input.")
                continue
            gcd_value = math.gcd(a, b)
            lcm_value = abs(a * b) // gcd_value if gcd_value else 0
            print(f"GCD = {gcd_value}, LCM = {lcm_value}")
        elif choice == 4:
            try:
                rows = int(input("Number of rows (1-9): "))
                if not 1 <= rows <= 9:
                    raise ValueError
            except ValueError:
                print("Rows must be between 1 and 9.")
                continue
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        elif choice == 5:
            pass  # Reserved for a future feature.
            print("This option is reserved for future development.")
        else:
            print("Unknown option. Try again.")


if __name__ == "__main__":
    main()
