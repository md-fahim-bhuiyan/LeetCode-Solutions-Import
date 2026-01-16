class Solution:
    def decode(self, encoded: list[int]) -> list[int]:
        n = len(encoded) + 1
        
        total_xor = 0
        for i in range(1, n + 1):
            total_xor ^= i
            
        except_first_xor = 0
        for i in range(1, n - 1, 2):
            except_first_xor ^= encoded[i]
            
        perm = [0] * n
        perm[0] = total_xor ^ except_first_xor
        
        for i in range(n - 1):
            perm[i + 1] = perm[i] ^ encoded[i]
            
        return perm