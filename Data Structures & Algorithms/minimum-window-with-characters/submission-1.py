from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        need = Counter(t)          # what the window must contain
        window = {}                # what the window contains now
        have, required = 0, len(need)   # distinct chars satisfied / needed
        best_len, best_l = float("inf"), 0
        l = 0

        for r, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                have += 1

            while have == required:            # window is valid, so shrink it
                if r - l + 1 < best_len:
                    best_len, best_l = r - l + 1, l
                left = s[l]
                window[left] -= 1
                if left in need and window[left] < need[left]:
                    have -= 1
                l += 1

        return "" if best_len == float("inf") else s[best_l:best_l + best_len]