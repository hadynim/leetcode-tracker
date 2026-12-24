from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: list[list[str]]):
        boxes = defaultdict(set)

        for i in range(len(board)):
            row = [val for val in board[i] if val != "."]
            if len(row) != len(set(row)):
                return False

        for col in zip(*board):
            nums = [val for val in col if val != "."]
            if len(nums) != len(set(nums)):
                return False

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue

                box_key = (r // 3, c // 3)

                if val in boxes[box_key]:
                    return False

                boxes[box_key].add(val)

        return True
        