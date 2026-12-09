"""Make the row appear one symbol at a time.

flush=True shows each symbol immediately, even while the line is unfinished.
sleep(0.5) pauses the loop for half a second after each symbol.

Watch the line below grow. The stars appear half a second apart.

    How many repetitions? 3
    Which symbol? *
    * * *
"""

from time import sleep

times = int(input("How many repetitions? "))
symbol = input("Which symbol? ")

for _ in range(times):
    print(symbol, end=" ", flush=True)  # Show the symbol before pausing.
    sleep(0.5)

print()
