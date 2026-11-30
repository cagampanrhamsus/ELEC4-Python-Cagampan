# Name: Cagampan, Rhamsus Joshua C.
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: November 30, 2026


# Base case: n is 0 or 1. Recursive call: n * factorial(n - 1).
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is only defined here for non-negative integers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n is 0 or 1. Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci index must be a non-negative integer.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0. Recursive call: n + sum_numbers(n - 1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: the list is empty. Recursive call: search the remaining list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# Base case: count is 0. Recursive call: print the remaining terms with the next pair.
def print_fibonacci_terms(count, first=0, second=1):
    if count <= 0:
        return
    print(first, end=" " if count > 1 else "\n")
    print_fibonacci_terms(count - 1, second, first + second)


def read_non_negative_integer(prompt):
    try:
        value = int(input(prompt))
    except ValueError:
        print("Invalid input. Enter a whole number.")
        return None
    if value < 0:
        print("Enter a non-negative whole number.")
        return None
    return value


def main():
    while True:
        print("\nRecursion Toolkit")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum from 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            number = read_non_negative_integer("Enter n: ")
            if number is not None:
                print(f"{number}! = {factorial(number)}")
        elif choice == "2":
            count = read_non_negative_integer("How many Fibonacci terms? ")
            if count is not None:
                if count == 0:
                    print("There are no terms to display.")
                else:
                    print(f"First {count} term(s): ", end="")
                    print_fibonacci_terms(count)
                    print(f"Fibonacci({count - 1}) = {fibonacci(count - 1)}")
        elif choice == "3":
            number = read_non_negative_integer("Enter n: ")
            if number is not None:
                print(f"Sum from 1 to {number} = {sum_numbers(number)}")
        elif choice == "4":
            items = input("Enter list items separated by commas: ").split(",")
            items = [item.strip() for item in items if item.strip()]
            target = input("Enter the value to search for: ").strip()
            print(f"Found: {search(items, target)}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select a number from 1 to 5.")


if __name__ == "__main__":
    main()
