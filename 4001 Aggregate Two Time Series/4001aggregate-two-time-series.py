class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        i, j = len(series1) - 1, len(series2) - 1
        val1 = val2 = 0
        ans = []
        
        while i >= 0 or j >= 0:
            if i >= 0 and j >= 0:
                if series1[i][0] > series2[j][0]:
                    t = series1[i][0]
                    val1 = series1[i][1]
                    i -= 1
                elif series1[i][0] < series2[j][0]:
                    t = series2[j][0]
                    val2 = series2[j][1]
                    j -= 1
                else:
                    t = series1[i][0]
                    val1 = series1[i][1]
                    val2 = series2[j][1]
                    i -= 1
                    j -= 1
            elif i >= 0:
                t = series1[i][0]
                val1 = series1[i][1]
                i -= 1
            else:
                t = series2[j][0]
                val2 = series2[j][1]
                j -= 1
                
            ans.append([t, val1 + val2])
            
        ans.reverse()
        return ans