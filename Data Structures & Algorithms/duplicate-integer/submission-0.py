class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_len = len(nums)
        hash = {}

        for i in nums:
            hash[i] = hash.get(i, 0) + 1
            if hash[i] > 1:
                return True
        # for key, value in hash.items():
        #     if hash[value] > 1:
        #         return True
            
        return False
    

solution = Solution()
result = solution.hasDuplicate([1, 2, 3, 3])

if result == True:
    print("true")
else:
    print("false")