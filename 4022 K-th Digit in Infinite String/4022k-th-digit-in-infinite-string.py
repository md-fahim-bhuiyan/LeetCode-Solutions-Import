class Solution(object):
    def kthDigit(self, k):
        if k <= 9:
            return k
        k -= 9
        L = 2
        while True:
            group_total = 9 * L * (10 ** (L - 1))
            if k <= group_total:
                break
            k -= group_total
            L += 1
        
        b_start = 10 ** (L - 2)
        block_size = 10 * L
        block_index = (k - 1) // block_size
        pos_in_block = (k - 1) % block_size
        b = b_start + block_index
        start_num = 10 * b
        
        if b % 2 == 0:
            numbers = list(range(start_num, start_num + 10))
        else:
            numbers = list(range(start_num + 9, start_num - 1, -1))
        
        idx = pos_in_block // L
        digit_idx = pos_in_block % L
        number = numbers[idx]
        return int(str(number)[digit_idx])