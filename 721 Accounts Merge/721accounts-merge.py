from collections import defaultdict

class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        self.parent[self.find(x)] = self.find(y)

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        uf = UnionFind()
        email_to_name = {}

        # Step 1: Union emails in the same account
        for account in accounts:
            name = account[0]
            first_email = account[1]
            for email in account[1:]:
                uf.union(first_email, email)
                email_to_name[email] = name

        # Step 2: Group emails by their root parent
        roots = defaultdict(list)
        for email in email_to_name:
            root = uf.find(email)
            roots[root].append(email)

        # Step 3: Format the output
        merged_accounts = []
        for root, emails in roots.items():
            merged_accounts.append([email_to_name[root]] + sorted(emails))

        return merged_accounts
