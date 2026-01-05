'''
🧠 Core Idea
A filled digit must not appear more than once in its row, column, or 3×3 sub-box.
Key points:
•	Empty cells (".") are ignored
•	We only detect duplicates
•	If any rule is violated → invalid immediately
🧩 Big-Picture Strategy
Instead of checking rows, columns, and boxes separately with nested loops, we:
•	Traverse the board once
•	Track seen digits using sets
•	Use three independent constraints:
    o	(row, digit)
    o	(column, digit)
    o	(box, digit)
If any constraint is violated → return False.
🔍 Step-by-Step Logic
For each filled cell (r, c) with value d:
1.	Check if d already appeared in row r
2.	Check if d already appeared in column c
3.	Check if d already appeared in its 3×3 sub-box
The sub-box index is:
box_index = (r // 3, c // 3)


'''
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        N = len(board)
        # Sets to track seen digits
        rows = [set() for _ in range(N)]
        cols = [set() for _ in range(N)]
        boxes = [set() for _ in range(N)]
            
        # Iterate through each cell
        for r in range(N):
            for c in range(N):
                val = board[r][c]

                # Skip empty cells
                if val == ".":
                    continue

                # Convert char to int (optional, but clearer)
                num = int(val)

                # Compute box index (0 to 8)
                box_idx = (r // 3) * 3 + (c // 3)

                # Check row constraint
                if num in rows[r]:
                    return False

                # Check column constraint
                if num in cols[c]:
                    return False

                # Check box constraint
                if num in boxes[box_idx]:
                    return False

                # Record the digit
                rows[r].add(num)
                cols[c].add(num)
                boxes[box_idx].add(num)

        # All checks passed
        return True

        
        
        