from collections import deque, defaultdict
from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        storage = defaultdict(list)
        q = deque([(root, 0)])
        while q:
            cur, group = q.popleft()
            if cur is None:
                continue
            storage[group].append(cur.val)
            q.append((cur.left, group + 1))
            q.append((cur.right, group + 1))
        return [storage[keys] for keys in storage.keys()]
# class Solution:
#     def levelOrder(self, root: TreeNode) -> List[List[int]]:
#         d = collections.defaultdict(list)
#
#         def f(r, i):
#             if r:
#                 d[i].append(r.val)
#                 f(r.left, i + 1)
#                 f(r.right, i + 1)
#
#         f(root, 0)
#         return [*d.values()]


# class Solution:
#     def levelOrder(self, root: TreeNode) -> List[List[int]]:
#         ans, d = [], [root] if root else []
#         print(d)
#         while d:
#             ans.append([t.val for t in d])
#             # print('2=>'+t.val)
#             d = [r for t in d for r in (t.left, t.right) if r]
#         return ans
#
#
# s = Solution()
# s.levelOrder([3, 9, 20, None, None, 15, 7])
