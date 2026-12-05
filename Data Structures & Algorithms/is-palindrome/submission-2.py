class Solution:

    def isPalindrome(self, s: str) -> bool :
        s = s.lower()
        left, right = 0, len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            elif not s[right].isalnum():
                right -= 1
                continue
            if s[left] == s[right]:
                print("s[left] == s[right]", s[left] == s[right])
                left += 1
                right -= 1
            else:
                return False

        return True

solution = Solution()
solution = solution.isPalindrome("Madam")
print(solution)
