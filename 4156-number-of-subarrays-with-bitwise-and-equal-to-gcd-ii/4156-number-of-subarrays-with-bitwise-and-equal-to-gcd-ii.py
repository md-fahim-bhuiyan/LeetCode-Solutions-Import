
from math import gcd

class Solution:
    def countSubarrays(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        size = len(nums)
        total_queries = len(queries)

        sorted_queries = sorted(
            range(total_queries),
            key=lambda idx: queries[idx][1]
        )

        answer = [0] * total_queries

        first_tree = [0] * (size + 2)
        second_tree = [0] * (size + 2)

        def add_value(tree, pos, value):
            while pos <= size + 1:
                tree[pos] += value
                pos += pos & -pos

        def get_sum(tree, pos):
            result = 0
            while pos > 0:
                result += tree[pos]
                pos -= pos & -pos
            return result

        def update_range(left, right, value):
            left += 1
            right += 1

            add_value(first_tree, left, value)
            add_value(first_tree, right + 1, -value)

            add_value(second_tree, left, value * (left - 1))
            add_value(second_tree, right + 1, -value * right)

        def get_prefix(pos):
            return pos * get_sum(first_tree, pos) - get_sum(second_tree, pos)

        def get_suffix(left):
            return get_prefix(size) - get_prefix(left)

        # Store (AND value, GCD value, starting range)
        states = []
        query_pos = 0

        for right, num in enumerate(nums):
            updated_states = []

            for and_val, gcd_val, start, end in states:
                new_and = and_val & num
                new_gcd = gcd(gcd_val, num)

                if (updated_states and
                    updated_states[-1][0] == new_and and
                    updated_states[-1][1] == new_gcd):

                    old = updated_states[-1]
                    updated_states[-1] = (new_and, new_gcd, old[2], end)
                else:
                    updated_states.append(
                        (new_and, new_gcd, start, end)
                    )

            if (updated_states and
                updated_states[-1][0] == num and
                updated_states[-1][1] == num):

                old = updated_states[-1]
                updated_states[-1] = (num, num, old[2], right)
            else:
                updated_states.append((num, num, right, right))

            states = updated_states

            for and_val, gcd_val, start, end in states:
                if and_val == gcd_val:
                    update_range(start, end, 1)

            while (query_pos < total_queries and
                   queries[sorted_queries[query_pos]][1] == right):

                idx = sorted_queries[query_pos]
                left = queries[idx][0]

                answer[idx] = get_suffix(left)
                query_pos += 1

        return answer