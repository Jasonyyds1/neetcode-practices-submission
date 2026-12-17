class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s)-1

        while i < j:
            left, right = s[i], s[j]
            if (left.isdigit() or left.isalpha()) and (right.isdigit() or right.isalpha()):
                if left.upper() != right.upper():
                    return False
                else:
                    i += 1
                    j -= 1
            elif left.isdigit() or left.isalpha():
                j -= 1
            else:
                i += 1
        
        return True