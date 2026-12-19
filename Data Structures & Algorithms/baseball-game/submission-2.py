class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []
        res = 0

        for s in operations:
            if s == "+":
                _sum = ans[-1]+ans[-2]
                res += _sum
                ans.append(_sum)
            elif s == "C":
                res-=ans.pop()
            elif s == "D":
                total = ans[-1]*2
                res+=total
                ans.append(total)
            else:
                num = int(s)
                ans.append(num)
                res+=int(num)
        
        return res