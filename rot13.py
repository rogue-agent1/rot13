#!/usr/bin/env python3
"""rot13 - ROT13 and Caesar cipher variants."""
import sys
def caesar(text,shift=13):
    result=[]
    for c in text:
        if "a"<=c<="z":result.append(chr((ord(c)-ord("a")+shift)%26+ord("a")))
        elif "A"<=c<="Z":result.append(chr((ord(c)-ord("A")+shift)%26+ord("A")))
        else:result.append(c)
    return"".join(result)
def rot13(text):return caesar(text,13)
def rot47(text):
    return"".join(chr(33+(ord(c)-33+47)%94) if 33<=ord(c)<=126 else c for c in text)
def atbash(text):
    result=[]
    for c in text:
        if "a"<=c<="z":result.append(chr(ord("z")-ord(c)+ord("a")))
        elif "A"<=c<="Z":result.append(chr(ord("Z")-ord(c)+ord("A")))
        else:result.append(c)
    return"".join(result)
def brute_force(text):
    for i in range(26):print(f"  shift {i:>2}: {caesar(text,i)}")
if __name__=="__main__":
    if len(sys.argv)<2:print("Usage: rot13.py <text> [--shift N|--rot47|--atbash|--brute]");sys.exit(1)
    text=sys.argv[1]
    if "--rot47" in sys.argv:print(rot47(text))
    elif "--atbash" in sys.argv:print(atbash(text))
    elif "--brute" in sys.argv:brute_force(text)
    elif "--shift" in sys.argv:
        i=sys.argv.index("--shift");print(caesar(text,int(sys.argv[i+1])))
    else:print(rot13(text))
