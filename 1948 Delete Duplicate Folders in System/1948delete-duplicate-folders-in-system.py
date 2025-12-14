from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = dict()
        self.serial = ""
        self.name = ""
        self.is_deleted = False

class Solution:
    def deleteDuplicateFolder(self, paths: list[list[str]]) -> list[list[str]]:
        root = TrieNode()

        # Step 1: Build the Trie
        for path in paths:
            curr = root
            for name in path:
                if name not in curr.children:
                    curr.children[name] = TrieNode()
                    curr.children[name].name = name
                curr = curr.children[name]

        serial_count = defaultdict(int)
        duplicates = set()

        # Step 2: Serialize subtrees
        def serialize(node):
            if not node.children:
                node.serial = ""
                return ""
            
            # Create a string like: (child1_name#child1_serial)(child2_name#child2_serial)...
            serial_parts = []
            for child in sorted(node.children):
                child_serial = serialize(node.children[child])
                serial_parts.append(f"({child}#{child_serial})")
            node.serial = "".join(serial_parts)
            serial_count[node.serial] += 1
            if serial_count[node.serial] == 2:
                duplicates.add(node.serial)
            return node.serial

        serialize(root)

        # Step 3: Remove duplicates
        def mark_deletions(node):
            if node.serial in duplicates:
                node.is_deleted = True
                return
            for child in node.children.values():
                mark_deletions(child)

        mark_deletions(root)

        # Step 4: Collect valid paths
        result = []

        def collect_paths(node, path):
            for name, child in node.children.items():
                if not child.is_deleted:
                    new_path = path + [name]
                    result.append(new_path)
                    collect_paths(child, new_path)

        collect_paths(root, [])

        return result
