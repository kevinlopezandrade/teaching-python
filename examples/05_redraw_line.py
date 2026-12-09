r"""What would happen if we printed the next frame over this one?

end="\r" returns the cursor to the start of the line, ready for the next
frame to overwrite it. flush=True shows the frame before sleep pauses.

Run this with the same inputs as lesson 4. The rightmost star appears
first. After all three frames, your terminal looks like this.

    How many repetitions? 3
    Which symbol (one character)? *
     * * *
"""

from time import sleep

n = int(input("How many repetitions? "))
symbol = input("Which symbol (one character)? ")

row = [" "] * (2 * n)
index = len(row) - 1  # Start at the last cell.

while index >= 0:
    if index % 2 == 1:  # An odd index has remainder 1 when divided by 2.
        row[index] = symbol
        print("".join(row), end="\r", flush=True)
        sleep(0.5)
    else:
        row[index] = " "  # Keep the even cell blank for spacing.

    index -= 1  # Move left after either branch.

print()  # Finish the last frame with a newline.
