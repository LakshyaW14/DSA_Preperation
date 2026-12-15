 # Valid Sudoku 
# Every row has number 1-9
# Every col has number 1 -9
# Every 3x3 box has number 1 -9 

# Brute Force ( Separate passes )

def isValidSudoku(board: list[list[str]]) -> bool:

    # rows 
    for r in range (9):
        seen = set()
        for c in range(9):
            val = board[r][c]
            if val != '.':
                if val in seen :
                    return False
                seen.add(val)

    # Col 
    for c in range(9):
        seen = set()
        for r in range(9):
            val = board[r][c]
            if val != '.':
                if val in seen :
                    return False
                seen.add(val)

    # For box 
    # loop through starting indexes 
    for box_r in range(0, 9, 3):
        for box_c in range ( 0, 9, 3):
            seen = set()
            for r in range(box_r, box_r+3):
                for c in range(box_c, box_c+3):
                    val = board[r][c]
                    if val != '.':
                        if val in seen:
                            return False
                        seen.add(val)

    return True


# Tc O(3. N^2) -> (n^2) or (1) for fixed 9x9 box 
# SC O(n) or O(1) only one set of 9 is active at a time 

#--------------------------------------------
# Better Approach 
# ( Single pass with hashset )

def isValidSudoku_Better(board: list[list[str]]) -> bool:

    # hash set 
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in  range(9):
            val = board[r][c]

            if val == '.':
                continue 

            # Box indexes
            box_idx = ( r//3) * 3 + ( c//3)

            if ( val in rows[r]) or ( val in cols[c]) or ( val in boxes[box_idx]):
                return False

            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)

    return True

# Tc O(N^2) single pass or O(1) 
# Sc O(3.N^2) -> O(n^2) or O(1)
# 
# -------------------------------------------------- 

# Valid
board1 = [
    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
    [".", "9", "8", ".", ".", ".", ".", "6", "."],
    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
    [".", "6", ".", ".", ".", ".", "2", "8", "."],
    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
    [".", ".", ".", ".", "8", ".", ".", "7", "9"]
]


# invalid board 
board2  = [
    ["8", "3", ".", ".", "7", ".", ".", ".", "."],
    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
    [".", "9", "8", ".", ".", ".", ".", "6", "."],
    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
    [".", "6", ".", ".", ".", ".", "2", "8", "."],
    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
    [".", ".", ".", ".", "8", ".", ".", "7", "9"]
]


# print(isValidSudoku(board1))
# print(isValidSudoku(board2))

print(isValidSudoku_Better(board1))
print(isValidSudoku_Better(board2))
