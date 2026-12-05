import os

# One-sentence Moon restaurant review: verdict, complaint, atmosphere, bill.
LINE = "Two stars: the candlelit craters looked gorgeous but the regolith risotto was gritty, the waiter floated off mid-order, and the bill — $3,900 plus a 27-day return trip — left me as cold and airless as the dining room."

assert 1 <= len(LINE) <= 240
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
