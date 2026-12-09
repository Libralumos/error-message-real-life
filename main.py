import os

# One sentence (21 words): a deadpan error message for a phone at 2%.
CODE = "ERR_BATTERY_LOW"
PROBLEM = "Your phone is at 2% because you said 'just five more minutes' four hours ago."
ADVICE = "Please plug in and reflect."
LINE = f"{CODE}: {PROBLEM} {ADVICE}"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
