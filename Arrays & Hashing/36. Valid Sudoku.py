from collections import defaultdict

# SOLUTION 1:

# class Solution:
#     def isValidSudoku(self, board: list[list[str]]):
#         boxes = defaultdict(set)

#         for i in range(len(board)):
#             row = [val for val in board[i] if val != "."]
#             if len(row) != len(set(row)):
#                 return False

#         for col in zip(*board):
#             nums = [val for val in col if val != "."]
#             if len(nums) != len(set(nums)):
#                 return False

#         for r in range(9):
#             for c in range(9):
#                 val = board[r][c]
#                 if val == '.':
#                     continue

#                 box_key = (r // 3, c // 3)

#                 if val in boxes[box_key]:
#                     return False

#                 boxes[box_key].add(val)

#         return True


# SOLUTION 2:

class Solution:
    def isValidSudoku(self, board: list[list[str]]):
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue

                if (board[r][c] in rows[r]) or (board[r][c] in cols[c]) or (board[r][c] in boxes[(r // 3, c // 3)]):
                    return False

                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                boxes[(r // 3, c // 3)].add(board[r][c])

        return True