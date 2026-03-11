#!/usr/bin/env python3
"""rot13 - ROT13/ROTn cipher encoder/decoder. Zero deps."""
import sys

def rotn(text, n=13):
    result = []
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result.append(chr((ord(c) - base + n) % 26 + base))
        else:
            result.append(c)
    return "".join(result)

def main():
    n = 13
    if "-n" in sys.argv:
        idx = sys.argv.index("-n")
        n = int(sys.argv[idx+1])
        sys.argv.pop(idx); sys.argv.pop(idx)
    if len(sys.argv) > 1:
        print(rotn(" ".join(sys.argv[1:]), n))
    else:
        for line in sys.stdin:
            print(rotn(line.rstrip("\n"), n))

if __name__ == "__main__":
    main()
