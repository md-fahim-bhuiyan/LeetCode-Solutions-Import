from collections import defaultdict

class Solution:
    def displayTable(self, orders):
        table_map = defaultdict(lambda: defaultdict(int))
        foods = set()

        for _, table, food in orders:
            table = int(table)
            table_map[table][food] += 1
            foods.add(food)

        foods = sorted(foods)
        tables = sorted(table_map.keys())

        result = []
        result.append(["Table"] + foods)

        for table in tables:
            row = [str(table)]
            for food in foods:
                row.append(str(table_map[table].get(food, 0)))
            result.append(row)

        return result
