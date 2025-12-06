from collections import deque

class BSTIterator:
    def __init__(self, root):
        self.stack = deque()
        self.push_lefts(root)

    def peek(self):
        return self.stack[-1].val

    def next(self):
        node = self.stack.pop()
        self.push_lefts(node.right)

    def hasNext(self):
        return len(self.stack) > 0

    def push_lefts(self, node):
        while node:
            self.stack.append(node)
            node = node.left


class Solution:
    def getAllElements(self, root1, root2):
        ans = []
        it1 = BSTIterator(root1)
        it2 = BSTIterator(root2)

        while it1.hasNext() and it2.hasNext():
            if it1.peek() < it2.peek():
                ans.append(it1.peek())
                it1.next()
            else:
                ans.append(it2.peek())
                it2.next()

        while it1.hasNext():
            ans.append(it1.peek())
            it1.next()

        while it2.hasNext():
            ans.append(it2.peek())
            it2.next()

        return ans
