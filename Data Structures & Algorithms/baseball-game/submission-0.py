class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []

        for s in operations:
            if s == "+":
                prev = ans.pop()
                curr = ans[-1]
                ans.append(prev)
                ans.append(prev+curr)
            elif s == "C":
                ans.pop()
            elif s == "D":
                ans.append(ans[-1]*2)
            else:
                ans.append(int(s))
        
        return sum(ans)