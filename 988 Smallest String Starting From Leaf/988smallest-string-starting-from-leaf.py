class Solution:
    def smallestFromLeaf(self, root):
        self.ans = ""
        
        def dfs(node, path):
            if not node:
                return
            path += chr(node.val + ord('a'))
            if not node.left and not node.right:
                rev_path = path[::-1]
                if self.ans == "" or self.ans > rev_path:
                    self.ans = rev_path
            dfs(node.left, path)
            dfs(node.right, path)
        
        dfs(root, "")
        return self.ans
