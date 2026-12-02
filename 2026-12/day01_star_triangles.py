# Day 01: Star Triangle Patterns in Python

def right_triangle(rows: int) -> None:
    for i in range(1, rows + 1):
        print("*" * i)


def centered_pyramid(rows: int) -> None:
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        stars = "*" * (2 * i - 1)
        print(spaces + stars)


if __name__ == "__main__":
    n = 5
    print("Right Triangle:")
    right_triangle(n)
    print("\nCentered Pyramid:")
    centered_pyramid(n)
