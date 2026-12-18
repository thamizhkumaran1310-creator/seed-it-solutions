"""
Problem: Q0.26 - Scan String Until Lowercase Letter
Category: Math
Difficulty: Beginner
Level: Level 1
Track: CCD
Tags: .c, programming
Platform: SEED-IT Platform (https://seed-it.com)
Date Solved: 2026-12-18
Language: python3
Test Cases: 30 / 30 Passed (100%)
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    # Write your solution here
    s=input()
    result=""

    for ch in s:
        if ch.islower():
            break
        result +=ch
    print(result.strip())
    pass

if __name__ == '__main__':
    main()
