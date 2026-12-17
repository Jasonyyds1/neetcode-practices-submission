class Solution:
    def isValid(self, s: str) -> bool:
        lst = []

        for i in range(len(s)):
            lst.append(s[i])
            if len(lst) == 1 and lst[len(lst)-1] in ']})':
                return False
            elif lst[len(lst)-1] in "]})":
                temp = lst.pop()
                last = lst.pop()
                if last == "(" and temp != ')':
                    return False
                elif last == '[' and temp != ']':
                    return False
                elif last == '{' and temp != '}':
                    return False

        return True if len(lst) == 0 else False 