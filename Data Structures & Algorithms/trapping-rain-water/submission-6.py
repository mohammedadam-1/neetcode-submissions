class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        h = height
        l, r = 0, len(h) - 1
        l_max, r_max = h[l], h[r]
        water = 0

        while l < r:
            if l_max < r_max:
                l += 1
                l_max = max(l_max, h[l])
                water += l_max - h[l]
            else:
                r -= 1
                r_max = max(r_max, h[r])
                water += r_max - h[r]

        return water