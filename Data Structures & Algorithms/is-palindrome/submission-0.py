class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        if len(s) < 1:
            return True

        last_char = s[-1]
        first_char = s[0]
        if not first_char.isalnum():
            s = s[1:]  #remove fist char
            return self.isPalindrome(s)
        elif not last_char.isalnum():
            s = s[:-1]
            return self.isPalindrome(s)
        last_char = s[-1]
        first_char = s[0]
        text = s[1:-1]

        if first_char == last_char:
            return self.isPalindrome(text)
        else:
            return False


solution = Solution().isPalindrome("Madam")
print(solution)