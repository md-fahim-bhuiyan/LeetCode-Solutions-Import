class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        total_sum = 0
        
        for num in range(num1, num2 + 1):
            s = str(num)
            n = len(s)
            
            # Numbers with fewer than 3 digits have a waviness of 0
            if n < 3:
                continue
                
            # Check every digit that has both a left and right neighbor
            for i in range(1, n - 1):
                # Check for a Peak
                if s[i] > s[i - 1] and s[i] > s[i + 1]:
                    total_sum += 1
                # Check for a Valley
                elif s[i] < s[i - 1] and s[i] < s[i + 1]:
                    total_sum += 1
                    
        return total_sum
