"""
Logic Box: Pattern Generator and Number Analyzer

A menu-driven program demonstrating loops, range(), nested loops,
break, continue, and pass.
"""


def generate_pattern():
    """Print a right-aligned triangle using nested loops."""
    print("\nRight-aligned triangle")
    while True:
        try:
            rows = int(input("Enter the number of rows: "))
        except ValueError:
            print("Invalid input: please enter a whole number.")
            return

        if rows <= 0:
            print("Invalid row count. Pattern generation stopped.")
            break
        break

    if rows > 0:
        for row in range(1, rows + 1):
            # Print leading spaces, then the stars for this row.
            for _ in range(rows - row):
                print(" ", end="")
            for _ in range(row):
                print("*", end="")
            print()


def analyze_numbers():
    """Display odd/even status and the sum of an inclusive range."""
    print("\nNumber Analyzer")
    try:
        start = int(input("Enter the start number: "))
        end = int(input("Enter the end number: "))
    except ValueError:
        print("Invalid input: please enter whole numbers.")
        return

    if start > end:
        print("The start number must be less than or equal to the end number.")
        return

    total = 0
    print(f"\nAnalysis from {start} to {end}:")
    for number in range(start, end + 1):
        if number == 0:
            # Zero is even; no special operation is needed here.
            pass
        if number % 2 == 0:
            print(f"{number}: Even")
        else:
            print(f"{number}: Odd")
        total += number

    print(f"Sum of all numbers: {total}")


def future_extension():
    """Placeholder for an additional feature that may be added later."""
    pass


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        print("\n===== LOGIC BOX =====")
        print("1. Generate a right-aligned triangle")
        print("2. Analyze a range of numbers")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            generate_pattern()
        elif choice == "2":
            analyze_numbers()
        elif choice == "3":
            print("Thank you for using Logic Box. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
            continue


if __name__ == "__main__":
    main()
