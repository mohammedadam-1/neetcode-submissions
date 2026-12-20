class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        freq_count = {}
        longest_sub = 0
        max_freq = 0
        for r in range(len(s)): 
            freq_count[s[r]] = freq_count.get(s[r], 0) + 1

            max_freq = max(max_freq, freq_count[s[r]])

            if (r - l + 1) - max_freq > k:
                freq_count[s[l]] -=1 
                l += 1

            longest_sub = max(longest_sub, r-l+1)

        
        return longest_sub

            