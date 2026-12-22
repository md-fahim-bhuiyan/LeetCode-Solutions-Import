class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_index = {val: i for i, val in enumerate(inorder)}
        self.pre_idx = 0
        
        def array_to_tree(left, right):
            if left > right:
                return None
            
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)
            
            idx = inorder_index[root_val]
            root.left = array_to_tree(left, idx - 1)
            root.right = array_to_tree(idx + 1, right)
            return root
        
        return array_to_tree(0, len(inorder) - 1)
