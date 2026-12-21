class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        max_len = 0
        unique = set()
        for r in range(len(s)):
            
            while s[r] in unique:
                unique.remove(s[l])
                l += 1
            
            unique.add(s[r])

            max_window = r - l + 1
            max_len = max(max_len, max_window)

        return max_len
            
