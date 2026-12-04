from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # result = []
        for i in range(len(nums)):

            for j in range(len(nums)):

                if i == j:
                    continue

                if nums[i] + nums[j] == target:
                    result = [i, j]          
                    result.sort()
                    print(type(result))
                    print("result in loop", result)
                    return result

        # print("result: ", result)

solution = Solution()
result = solution.twoSum([3,4,5,6], 7)