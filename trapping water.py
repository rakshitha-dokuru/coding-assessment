"""Q5. Trapping Rain Water (Hard) Given n non-negative integers representing an elevation map where the width of each bar is how much water it can trap after raining. Constraints: 1 ≤ n ≤ 2 × 105, 0 ≤ height[i] ≤ 105 Example: height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1] → Output: 6 Expected Complexity: O(n) time, O(1) extra space. 1 , compute"""
class Solution:
    def trap(self, height):
        lo, hi = 0, len(height) - 1
        wall_l = wall_r = water = 0
        while lo < hi:
            if height[lo] < height[hi]:
                h = height[lo]
                if h > wall_l: wall_l = h
                else: water += wall_l - h
                lo += 1
            else:
                h = height[hi]
                if h > wall_r: wall_r = h
                else: water += wall_r - h
                hi -= 1
        return water
