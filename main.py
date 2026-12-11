import os


# The explicit update notice makes the interruption clear immediately.
# Restoring forty tabs sets up a familiar promise of recovery.
# The unsaved email lands the joke on lost effort to sound professional.
ENTRY = "Restart required to install updates. We'll restore your 40 tabs. Please make that unsaved email sound employable again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
