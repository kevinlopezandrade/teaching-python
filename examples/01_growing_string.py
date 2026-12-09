"""Build a row one symbol at a time.

The for loop runs once per repetition. Each pass uses += to add the symbol
to the row, prints the row so far, then adds a space for the next symbol.

    How many repetitions? 3
    Which symbol? *
    *
    * *
    * * *
"""

times = int(input("How many repetitions? "))
symbol = input("Which symbol? ")

row = ""
for _ in range(times):
    row += symbol
    print(row)
    row += " "
