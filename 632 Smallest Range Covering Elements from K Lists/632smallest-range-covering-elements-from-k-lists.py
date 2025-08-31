from typing import List
from collections import Counter
from math import inf

class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        # Create a list of (value, list_index) tuples from all lists
        # This flattens all lists while keeping track of which list each element came from
        elements = [(value, list_index) for list_index, list_values in enumerate(nums) for value in list_values]
      
        # Sort elements by their values
        elements.sort()
      
        # Counter to track how many lists are represented in current window
        list_counter = Counter()
      
        # Initialize the answer with the widest possible range
        min_range = [-inf, inf]
      
        # Left pointer for sliding window
        left = 0
      
        # Right pointer iterates through sorted elements
        for right, (right_value, list_index) in enumerate(elements):
            # Add current element's list to the counter
            list_counter[list_index] += 1
          
            # Try to shrink window from left while all lists are represented
            while len(list_counter) == len(nums):
                # Get the left boundary value
                left_value = elements[left][0]
              
                # Calculate range difference
                current_range_diff = right_value - left_value - (min_range[1] - min_range[0])
              
                # Update answer if we found a smaller range
                # or same range but with smaller starting point
                if current_range_diff < 0 or (current_range_diff == 0 and left_value < min_range[0]):
                    min_range = [left_value, right_value]
              
                # Remove leftmost element from window
                left_list_index = elements[left][1]
                list_counter[left_list_index] -= 1
              
                # Remove list from counter if no elements remain from it
                if list_counter[left_list_index] == 0:
                    list_counter.pop(left_list_index)
              
                # Move left pointer forward
                left += 1
      
        return min_range
