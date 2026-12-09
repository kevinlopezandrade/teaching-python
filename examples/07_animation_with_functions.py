"""Organize the animation from lesson 5 into three functions.

A function is a named block of code. The def line defines it. Calling
setup(n, symbol) runs its code, and return gives the prepared row back.

Each position in row holds one character. For three stars, setup returns
[" ", " ", "*"]. What happens when we call update(row, 2, "*")?
It puts "*" at index 1 and returns 1. draw adds the spaces between cells.

With these inputs, the rightmost star appears first. The final frame is

    How many repetitions? 3
    Which symbol (one character)? *
     * * *
"""

from time import sleep


def setup(n, symbol):
    """Make one cell per repetition and fill the rightmost cell."""
    row = [" "] * n
    if n > 0:
        row[n - 1] = symbol
    return row


def draw(row):
    """Print the current row on the same terminal line."""
    print(" " + " ".join(row), end="\r", flush=True)


def update(row, index, symbol):
    """Move one cell left and fill it if it is inside the row."""
    next_index = index - 1
    if next_index >= 0:
        row[next_index] = symbol
    return next_index


n = int(input("How many repetitions? "))
symbol = input("Which symbol (one character)? ")
frame_delay = 0.5
row = setup(n, symbol)
index = len(row) - 1
while index >= 0:
    draw(row)
    sleep(frame_delay)
    index = update(row, index, symbol)

print()  # Leave the cursor on the line below the animation.
