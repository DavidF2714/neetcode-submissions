class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []

        for s in operations:
            if s == "+":
                ans.append(ans[-1]+ans[-2])
            elif s == "C":
                ans.pop()
            elif s == "D":
                ans.append(ans[-1]*2)
            else:
                ans.append(int(s))
        
        return sum(ans)