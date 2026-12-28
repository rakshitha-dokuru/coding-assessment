""" Q1. Two Sum (Easy) Given an integer array nums and an integer target , return the indices numbers such that [i, j] (where i ≠ j) of two nums[i] + nums[j] == target. Assume exactly one valid answer exists, and you may not use the same element twice. Constraints: 2 ≤ nums.length ≤ 105, −109 ≤ nums[i], target ≤ 109 Example: nums = [2, 7, 11, 15], target = 9 → Output: Expected Complexity: O(n) time, O(n) space. [0, 1] """
class Solution:
    def twoSum(self, nums, target):
        where = {}
        for pos, val in enumerate(nums):
            other =  where.get(target - val)
            if other is not None:
                return [other, pos]
            where[val] = pos
