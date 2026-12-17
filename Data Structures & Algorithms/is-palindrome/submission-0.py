class Solution:
    def isPalindrome(self, s: str) -> bool:
        strs = ""
        for i in s.lower():
            if 47 < ord(i) < 58 or 96 < ord(i) < 123:
                strs += i
        left = 0
        right = len(strs)-1
        while left <= right:
            if strs[left] != strs[right]:
                return False
            else:
                left += 1
                right -= 1
        return True