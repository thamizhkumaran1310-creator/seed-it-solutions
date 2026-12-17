"""
Problem: Q0.18 - Format Float with Variable Precision
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-17
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    # Write your solution here
    val, k=input().split()
    k=int(k)
  
    print(f"{float(val):.{k}f}")
    pass

if __name__ == '__main__':
    main()
