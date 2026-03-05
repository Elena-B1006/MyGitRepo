# -*- coding: utf-8 -*-
"""
Created on Thu Feb 26 06:14:37 2026

@author: lbouzar
"""
def find_max(nums):
    max_value = 0
    for num in nums:
        if num > max_value:
            max_value = num
    return max_value
print(find_max([-10, -3, -50]))

print("This buggy code is not fixed yet, but this sentence has been newly added.")
