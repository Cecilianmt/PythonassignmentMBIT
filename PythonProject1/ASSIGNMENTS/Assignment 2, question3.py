# Function to generate pyramid row
def generate_row(i):
    # Increasing numbers
    for j in range(1, i + 1):
        print(j, end="")

    # Decreasing numbers
    for j in range(i - 1, 0, -1):
        print(j, end="")


# Function to print pyramid
def print_pyramid(n):
    for i in range(1, n + 1):

        # Print spaces
        for s in range(n - i):
            print(" ", end="")

        generate_row(i)
        print()


# Function to validate input
def get_input():
    try:
        n = int(input("Enter pyramid height: "))
        if n <= 0:
            raise ValueError
        return n
    except ValueError:
        print("Invalid input. Please enter a positive integer.")
        return None


# Main program
n = get_input()

if n:
    print_pyramid(n)