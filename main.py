#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — writes one Wi-Fi password joke to /output/entry.txt."""

import os

JOKE = "My Wi-Fi password was 'admin' until a hacker changed it \u2014 now I have to email him for permission to use my own internet."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
