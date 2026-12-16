 # Valid Sudoku 
# Every row must contain the digits 1-9 without repition 
# Every col must contain the digits 1 -9 without repition 
# Every of the nine 3x3 sub-boxes of the grid must contain the digits 1-9 without repition 
# Empty cells are indicated by '.'
from collections import defaultdict
# Brute Force ( three Separate passes )

def isValidSudoku(board: list[list[str]]) -> bool:

    # check all rows 
    for r in range (9):
        seen = set()
        for c in range(9):
            val = board[r][c]
            if val != '.':
                if val in seen :
                    return False
                seen.add(val)

    # check all Cols 
    for c in range(9):
        seen = set()
        for r in range(9):
            val = board[r][c]
            if val != '.':
                if val in seen :
                    return False
                seen.add(val)

    #  heck all boxes  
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


# Tc O(3. N^2) -> (n^2) or (1) for fixed 9x9 
# SC O(n) or O(1) only one set of up to 9 element is active at a time 

#--------------------------------------------
# Better Approach 
# ( Single pass with hashset )

def isValidSudoku_Better(board: list[list[str]]) -> bool:

    # hash set 
# Lookup Speed	Slightly faster (direct array index access)

    rows = [set() for _ in range(9)]        #[set(), set(), set(), set(), set(), set(), set(), set(), set()]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    
# Imagine the 9x9 into a large 3x3 grid 
 
    for r in range(9):
        for c in  range(9):
            val = board[r][c]

            if val == '.':
                continue 

            # Box indexes
            box_idx = ( r//3) * 3 + ( c//3) # Box index keys 

            # For cell [7,]
            # r//3 = 4//3 = 1 ( middle row of the grid )
            # c//3 = 3//3 = 1 ( first col of the grid )
            # ( 1*3) + 1 = 4 ( cell [4,3] belongs to box 4  )

            if ( val in rows[r]) or ( val in cols[c]) or ( val in boxes[box_idx]):
                return False

            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)
    return True


# defaultdict method 
def isValidSudoku(board: list[list[str]])-> bool:
    rows = defaultdict(set)
    cols = defaultdict(set)
    boxes = defaultdict(set)

    for r in range(9):
        for c in range (9):
            val = board[r][c]
            if val == ".":
                continue 

    # can directly use tuple for key 
            box_idx = ( r//3, c//3)

            if ( val in rows[r] ) or ( val in cols[c]) or ( val in boxes[box_idx]):
                return False

            rows[r].add(val)
            cols[c].add(val)
            boxes[box_idx].add(val)
    
    return True

    # lightly slower (dictionary hash lookup)

#(In practice, both have the exact same O(1) / O(N²) time and space complexity)

# Tc O(N^2) single pass or O(1)for 9x9
# Sc O(3.N^2) -> O(n^2) or O(1) stores up to 27 sets of 9 
# total items stored = ( nxn) + (nxn) + (nxn) -> 3.N^2 -> n^2
                        # rows   col     boxes  
# -------------------------------------------------- 

# Optimal approach ( single pass with bitmasking )

def isValidSudoku_Optimal(boards: list[list[str]]) -> bool:
    rows = [0] * 9  # [000000000] for digit 1 and 3 it becomes [0000000101]
    cols = [0] * 9
    boxes = [0] * 9

    for r in range(9):
        for c in range (9):
            val = boards[r][c]
            if val == '.':
                continue

                # Turn Digit into bit  ( bit = 1 << (val -1) left shifting the val in corresponding digit position 
            bit = 1 << (int(val) -1)

            box_idx = (r//3) * 3 + ( c//3)

            # duplicate checking  ( bitwise and )
            # new digit ( 000000101 & 000010000 ) -> 000000000 false = not duplicate 
            # duplicate digit ( 000000101 & 000000100 ) -> 000000100 True = duplicate 

            if ( rows[r] & bit) or ( cols[c] & bit ) or ( boxes[box_idx] & bit ):
                return False

            # Add with bit wise or 
            #new digit ( 000000101 | 000010000 ) -> 000010101  

            rows[r] |= bit
            cols[c] |= bit
            boxes[box_idx] |= bit

    return True

# TC O(N^2) or (O(1) for fixed 9x9) Single pass using O(1)cpu bitwise operator( no hashing overhead )
# SC O(3.N) -> O(N) ( or O(1)) - uses just 27 integers instead of 27 hash set objects
# 
# --------------------------------------------
 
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
