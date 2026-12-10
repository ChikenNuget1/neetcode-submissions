class Solution:
    def maxArea(self, heights: List[int]) -> int:
        water = []

        i = 0
        j = len(heights) - 1

        while i != j:

            water_level = (j - i) * min(heights[i], heights[j])

            water.append(water_level)

            if heights[i] <= heights[j]:
                i += 1
            elif heights[j] <= heights[i]:
                j -= 1

        return max(water)