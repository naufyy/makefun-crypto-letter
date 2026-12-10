import os

TEXT = """Hey —

I did the exact same thing in 2021. I woke up at 2 a.m., saw the red candles, and sold everything from my phone in the dark, like the dark would make it hurt less. It didn't.

Here's the one thing I wish someone had told me that night: the loss is already priced in. The money is gone whether you stare at the chart or not, so stop paying for it twice — once in cash, once in sleep. Write down what you did, in one sentence, on paper, and keep it by your bed. So next time your thumb hovers over Sell at 2 a.m., you have something to read instead.

You didn't break anything that can't be rebuilt. Call me when you're ready to talk about what comes next, not what went wrong.

— M"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
