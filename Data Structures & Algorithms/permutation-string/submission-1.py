class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        l = 0
        s1_count = {}
        s2_count = {}
        
        for i in s1:
            s1_count[i] = s1_count.get(i, 0) + 1

        for r in range(len(s2)):
            s2_count[s2[r]] = s2_count.get(s2[r], 0) + 1

            if (r - l + 1) > len(s1):
                s2_count[s2[l]] -= 1
                if s2_count[s2[l]] == 0:
                    del s2_count[s2[l]]
                l += 1

            if s1_count == s2_count:
                return True

        return False
            