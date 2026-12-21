from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()  # Stores indices in monotonically decreasing order of values
        l = 0

        for r in range(len(nums)):
            # Pop smaller values from the back of the deque
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # Remove left value from window if it's out of bounds
            if l > q[0]:
                q.popleft()

            # Once window size reaches k, record the max and slide left pointer
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1

        return output
