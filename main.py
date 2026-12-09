import os
LINE = "ERR_BATTERY_LOW: Your phone is at 2% because you said 'just five more minutes' four hours ago. Please plug in and reflect."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
