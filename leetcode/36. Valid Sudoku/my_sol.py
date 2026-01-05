class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # Horizontal check
        print("checking Horizontal")

        for row in board:
            valid_set = set()
            for char in row:
                if char != ".":
                    ele = int(char)
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("Horizontal success")

        # Vertical check
        print("checking Vertical")

        for col in range(9):
            valid_set = set()
            for row in board:
                if row[col] != ".":
                    ele = int(row[col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("Vertical success")

        # 3x3 check
        print("checking 3x3")
        print("cube 1")
        valid_set = set()
        for row in range(3):
            for col in range(3):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 2")
        valid_set = set()
        for row in range(3):
            for col in range(3, 6):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 3")
        valid_set = set()
        for row in range(3):
            for col in range(6, 9):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 4")
        valid_set = set()
        for row in range(3,6):
            for col in range(3):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 5")
        valid_set = set()
        for row in range(3,6):
            for col in range(3, 6):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 6")
        valid_set = set()
        for row in range(3,6):
            for col in range(6, 9):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 7")
        valid_set = set()
        for row in range(6,9):
            for col in range(3):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 8")
        valid_set = set()
        for row in range(6,9):
            for col in range(3, 6):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("cube 9")
        valid_set = set()
        for row in range(6,9):
            for col in range(6, 9):
                # code
                if board[row][col] != ".":
                    ele = int(board[row][col])
                    print(ele)
                    if ele in range(1,10) and ele not in valid_set:
                        valid_set.add(ele)
                    else:
                        return False

        print("3x3 success")

        return True