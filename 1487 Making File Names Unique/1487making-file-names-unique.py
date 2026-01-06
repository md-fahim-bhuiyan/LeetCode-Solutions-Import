class Solution:
    def getFolderNames(self, names):
        used = {}
        res = []
        for name in names:
            if name not in used:
                used[name] = 1
                res.append(name)
            else:
                k = used[name]
                while f"{name}({k})" in used:
                    k += 1
                new = f"{name}({k})"
                used[name] = k + 1
                used[new] = 1
                res.append(new)
        return res
