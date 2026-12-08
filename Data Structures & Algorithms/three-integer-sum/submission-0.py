class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        arr = []
        for i in range(1, len(nums)):
            key = nums[i]

            j = i-1

            while j >= 0 and nums[j] > key:
                nums[j+1] = nums[j]
                j -= 1

            nums[j+1] = key

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left, right = i+1, len(nums) - 1
            
            while left < right:
                if left > i+1 and  nums[left - 1] == nums[left]:
                    left += 1
                    continue
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    triplet = [nums[i], nums[left], nums[right]]
                    arr.append(triplet)
                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
                

        return arr
