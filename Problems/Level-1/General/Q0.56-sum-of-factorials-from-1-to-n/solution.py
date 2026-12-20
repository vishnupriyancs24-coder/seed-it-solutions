"""
Problem: Q0.56 - Sum of Factorials from 1 to N
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-20
Language: python
"""

n=int(input())
f=1
total=0
for i in range(1,n+1):
  f=f*i
  total=total+f
print(total)
