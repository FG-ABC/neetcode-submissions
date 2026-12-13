class Solution:
    def checker(self, groups: list[list[str]]) -> bool:
        for group in groups:
            seen = set()
            for item in group:
                if item in seen:
                    return False
                if (item != "."):
                    seen.add(item)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = [[] for _ in range(9)]
        columns = [[] for _ in range(9)]
        for rowI in list(range(9)):
            for colI in list(range(9)):
                item = board[rowI][colI]

                boxI = rowI // 3 * 3+ colI // 3
                boxes[boxI].append(item)

                columns[colI].append(item)

        output = self.checker(board) and self.checker(boxes) and self.checker(columns)
        return output