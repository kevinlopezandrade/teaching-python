"""Print one symbol per pass and keep them on the same line.

By default, print ends with a newline. Setting end=" " makes it finish
with a space. The final print() starts a new line after the loop.

    How many repetitions? 3
    Which symbol? *
    * * *
"""

times = int(input("How many repetitions? "))
symbol = input("Which symbol? ")

for _ in range(times):
    print(symbol, end=" ")

print()  # Move to the next line once the row is complete.
