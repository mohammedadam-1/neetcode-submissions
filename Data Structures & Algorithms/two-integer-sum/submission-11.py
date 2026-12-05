from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hash_map = {}

        for i, n in enumerate(nums):
            need_num = target - n

            if need_num in hash_map:
                return [hash_map[need_num], i]
            hash_map[n] = i

solution = Solution()
result = solution.twoSum([3,4,5,6], 7)