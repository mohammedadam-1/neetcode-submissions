class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        if len(s) <= 1:
            return True

        first_char = s[0]
        last_char = s[-1]

        if not first_char.isalnum():
            return self.isPalindrome(s[1:])
        elif not last_char.isalnum():
            return self.isPalindrome(s[:-1])

        if first_char == last_char:
            return self.isPalindrome(s[1:-1])
        else:
            return False

solution = Solution().isPalindrome("Madam?")
print(solution)