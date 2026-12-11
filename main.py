import os

# One honest popup line, no trailing newline: the gate counts characters.
ENTRY = "Restart required: the update you snoozed 14 times has stopped asking \u2014 restarting in 60 seconds. Your 40 unsaved tabs, the report due in 9 minutes, and the 3-hour render at 97% say goodbye."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
