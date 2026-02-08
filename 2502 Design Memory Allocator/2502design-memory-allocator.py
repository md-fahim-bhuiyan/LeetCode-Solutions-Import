class Allocator:
    def __init__(self, n: int):
        self.mem = [0] * n

    def allocate(self, size: int, mID: int) -> int:
        n = len(self.mem)
        cnt = 0
        start = 0

        for i in range(n):
            if self.mem[i] == 0:
                if cnt == 0:
                    start = i
                cnt += 1
                if cnt == size:
                    for j in range(start, start + size):
                        self.mem[j] = mID
                    return start
            else:
                cnt = 0

        return -1

    def freeMemory(self, mID: int) -> int:
        freed = 0
        for i in range(len(self.mem)):
            if self.mem[i] == mID:
                self.mem[i] = 0
                freed += 1
        return freed
