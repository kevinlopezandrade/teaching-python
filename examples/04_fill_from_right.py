"""Fill a row from right to left, printing one frame per line.

In s = "Hello", s[0] is "H" and s[4] is "o". What will you read if you
start at index 4 and move left one character at a time?

The animation walks backward through a list in the same way. Trace that
loop with n = 2. The four cells have indices 0 through 3.

    index    action                  row after the action
      3      place * and print       "   *"
      2      keep the space          "   *"
      1      place * and print       " * *"
      0      keep the space          " * *"

Sample run

    olleH
    Hello
    H$e$l$l$o
    How many repetitions? 3
    Which symbol (one character)? *
         *
       * *
     * * *
"""

from time import sleep

s = "Hello"
index = len(s) - 1
while index >= 0:
    print(s[index], end="")
    index -= 1
print()

# What if we start with a list of characters and want a single string?
letters = ["H", "e", "l", "l", "o"]
word = "".join(letters)  # Put the letters together with nothing between them.
print(word)
print("$".join(letters))  # This time put a dollar sign between the letters.

n = int(input("How many repetitions? "))
symbol = input("Which symbol (one character)? ")

# Strings are immutable. A list lets us replace a space with a symbol.
row = [" "] * (2 * n)  # Two cells per symbol, one for spacing and one to fill.
index = len(row) - 1  # Start at the last cell.

while index >= 0:
    if index % 2 == 1:  # An odd index has remainder 1 when divided by 2.
        row[index] = symbol
        print("".join(row), flush=True)  # Join the cells just as we joined the letters.
        sleep(0.5)
    else:
        row[index] = " "  # Keep the even cell blank for spacing.

    index -= 1  # Move left after either branch.
