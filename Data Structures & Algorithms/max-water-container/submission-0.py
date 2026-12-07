class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left, right = 0, len(heights) - 1

        max_area = (right - left) * min(heights[left], heights[right])

        while left < right:

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

            area = (right -left) * min(heights[left], heights[right])
            if area > max_area:
                max_area = area
        return max_area

solution = Solution()
result = solution.maxArea([1,7,2,5,4,7,3,6])
print(result)