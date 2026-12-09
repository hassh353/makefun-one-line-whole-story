#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line, One Whole Story.
Prints exactly one line."""
import sys

LINE = 'She sold the wedding ring to buy his train ticket home, and he spent the whole ride rehearsing a speech to a woman who had already forgiven him.'

def main() -> None:
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
