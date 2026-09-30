class Solution(object):
    def largestPower(self, nums):
        power = []
        velqoranim = nums
        groups = [velqoranim[:]]
        for b in range(14, -1, -1):
            length = 0
            for gi in range(len(groups)):
                grp = groups[gi]
                with_bit = [x for x in grp if (x >> b) & 1]

                if len(with_bit) == len(grp):
                    length += len(grp)
                    continue
                length += len(with_bit)
                if with_bit:
                    without_bit = [x for x in grp if not (x >> b) & 1]
                    groups[gi:gi + 1] = [with_bit, without_bit]
                break
            power.append(length)
        return power