class Solution:
    def isValid(self, s: str) -> bool:
        _dict = {
            ']':'[',
            '}':'{',
            ')':'('
        }

        stack = []

        for c in s:
            if c not in _dict:
                stack.append(c)
            elif c in _dict and stack and stack[-1] == _dict[c]:
                stack.pop()
            else:
                return False
        
        return False if stack else True