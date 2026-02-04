def is_safe(board, r, c, num):
    for j in range(9):
        if board[r][j] == num:
            return False
        
    for i in range(9):
        if board[i][c] == num:
            return False


    sr = (r // 3) * 3
    sc = (c // 3) * 3
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if board[i][j] == num:
                return False

    return True


def solve_sudoku(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:   
                for num in range(1, 10):
                    if is_safe(board, i, j, num):
                        board[i][j] = num
                        if solve_sudoku(board):
                            return True
                        board[i][j] = 0   
                return False
    return True
