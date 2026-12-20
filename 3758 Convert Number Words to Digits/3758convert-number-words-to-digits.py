d3 = {'one'  :'1', 'two'  :'2', 'six'  :'6'}
d4 = {'zero' :'0', 'four' :'4', 'five' :'5', 'nine':'9'}
d5 = {'three':'3', 'seven':'7', 'eight':'8'}


class Solution:
    def convertNumber(self, s: str) -> str:

        idx, n, ans = 0, len(s), []

        while idx < n:

            if   s[idx:idx+3] in d3:
                ans.append(d3[s[idx:idx+3]])
                idx+= 3
            elif s[idx:idx+4] in d4:
                ans.append(d4[s[idx:idx+4]])
                idx+= 4
            elif s[idx:idx+5] in d5:
                ans.append(d5[s[idx:idx+5]])
                idx+= 5   
            else: idx+= 1

        return ''.join(ans)