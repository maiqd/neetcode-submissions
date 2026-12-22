class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col_dic = defaultdict(set)
        row_dic = defaultdict(set)
        squard_dic = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[i])):
                val = board[i][j]
                if val == ".":
                    continue
                if val in col_dic[j] or val in row_dic[i] or val in squard_dic[(i // 3, j // 3)]:
                    return False

                col_dic[j].add(val)
                row_dic[i].add(val)
                squard_dic[(i // 3, j // 3)].add(val)
        return True
