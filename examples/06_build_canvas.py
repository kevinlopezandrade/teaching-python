"""Build a 2D canvas as a list of rows.

Each row is a list of characters, just like the row in lesson 5.
Look at the letters in grid below. If grid[1] picks the second row,
which letter will grid[1][0] pick?

Sample run

    ['D', 'E', 'F']
    D
    ['A', 'B', 'C']
    How many rows? 2
    How many columns? 3
    Which symbol (one character)? *
    ***
    ***
"""

grid = [
    ["A", "B", "C"],
    ["D", "E", "F"],
]
print(grid[1])     # Pick a row.
print(grid[1][0])  # Pick a cell in that row.

# append adds one item to the end of the same list.
row = ["A", "B"]
row.append("C")
print(row)

height = int(input("How many rows? "))
width = int(input("How many columns? "))
symbol = input("Which symbol (one character)? ")

canvas = []
for row_index in range(height):
    row = []  # Start a fresh row each time.
    for column_index in range(width):
        row.append(symbol)  # Add one cell to this row.
    canvas.append(row)  # Add the finished row to the canvas.

for row in canvas:
    print("".join(row))
