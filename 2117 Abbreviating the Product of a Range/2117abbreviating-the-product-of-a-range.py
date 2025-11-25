import math

class Solution:
    def abbreviateProduct(self, left: int, right: int) -> str:
        total_twos = 0
        total_fives = 0
        for x in range(left, right + 1):
            t = x
            while t % 2 == 0:
                total_twos += 1
                t //= 2
            t = x
            while t % 5 == 0:
                total_fives += 1
                t //= 5

        C = min(total_twos, total_fives)

        # use math.fsum for higher-precision accumulation of logs
        sum_log = math.fsum(math.log10(x) for x in range(left, right + 1))

        digits_after = int(math.floor(sum_log - C)) + 1

        if digits_after <= 10:
            prod = 1
            for x in range(left, right + 1):
                prod *= x
                while prod % 10 == 0:
                    prod //= 10
                prod %= 10**13
            return f"{prod}e{C}"

        MOD = 10**5
        suffix = 1
        for x in range(left, right + 1):
            t = x
            while t % 2 == 0:
                t //= 2
            while t % 5 == 0:
                t //= 5
            suffix = (suffix * (t % MOD)) % MOD

        extra_twos = total_twos - C
        extra_fives = total_fives - C
        if extra_twos > 0:
            suffix = (suffix * pow(2, extra_twos, MOD)) % MOD
        if extra_fives > 0:
            suffix = (suffix * pow(5, extra_fives, MOD)) % MOD

        # leading 5 digits calculation with improved numeric robustness
        total_log_nozeros = sum_log - C
        frac = total_log_nozeros - math.floor(total_log_nozeros)

        # compute value and use a small epsilon when converting to int to avoid
        # floating rounding down on near-integer values
        val = pow(10.0, frac + 4)
        first5 = int(val + 1e-10)

        # handle boundary where rounding/precision produced 100000 or more
        while first5 >= 100000:
            first5 //= 10

        # ensure 5-digit width (leading zeros if necessary)
        pre = str(first5).zfill(5)
        suf = str(suffix).zfill(5)

        return f"{pre}...{suf}e{C}"
