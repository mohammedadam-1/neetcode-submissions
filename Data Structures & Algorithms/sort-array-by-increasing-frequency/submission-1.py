from typing import List
class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        keys = {}
        
        for i in range(len(nums)):

            keys[nums[i]] = keys.get(nums[i], 0) + 1

        item_keys = list(keys.keys())
        item_values = list(keys.values())
        
        n = len(item_keys)
        for i in range(n):
            for j in range(n - 1):
                
                if item_values[j] > item_values[j+1] or (item_values[j] == item_values[j+1] and item_keys[j] < item_keys[j+1]):
                    item_values[j], item_values[j+1] = item_values[j+1], item_values[j]
                    item_keys[j], item_keys[j+1] = item_keys[j+1], item_keys[j]
                    
        print(item_keys)
        print(item_values)
        result = []
        for i in range(len(item_keys)):
            # Repeat the key as many times as its frequency value
            result.extend([item_keys[i]] * item_values[i])
        
        return result
solution = Solution()
result = solution.frequencySort([2,3,1,3,2])
print(result)