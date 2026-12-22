# E-ledger explainer - command-line version
# Run with:  python cli.py
#
# What it does, in plain English:
#   It asks which page you want and opens that HTML file in your
#   default web browser. No internet server is needed.

import webbrowser
from pathlib import Path

# The folder this script is in, where the HTML files are
HERE = Path(__file__).parent

# The pages you can choose from: number -> (name, file)
PAGES = {
    "1": ("Explainer (interactive T-accounts)", "explainer.html"),
    "2": ("What the explainer adds to the standard", "notes.html"),
}


def main():
    # Step 1: show the menu
    print("E-ledger explainer")
    for number, (name, _) in PAGES.items():
        print(f"  {number}. {name}")
    print("  q. Quit")

    # Step 2: keep asking until the user quits
    while True:
        choice = input("Choose a page: ").strip().lower()
        if choice == "q":
            break
        if choice not in PAGES:
            print("Please type 1, 2 or q.")
            continue

        # Step 3: open the chosen file in the browser
        name, file_name = PAGES[choice]
        path = HERE / file_name
        webbrowser.open(path.resolve().as_uri())
        print(f"Opened: {name}")


if __name__ == "__main__":
    main()
