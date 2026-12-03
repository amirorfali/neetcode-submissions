class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        # Step 1: binary search for the row that could contain target
        top, bot = 0, rows - 1
        while top <= bot:
            row = (top + bot) // 2
            if target > matrix[row][-1]:      # bigger than this row's last value
                top = row + 1                 # → it's in a row below
            elif target < matrix[row][0]:     # smaller than this row's first value
                bot = row - 1                 # → it's in a row above
            else:
                break                         # first <= target <= last → this row
        else:
            return False                      # no row can contain it

        # Step 2: normal binary search inside that row
        l, r = 0, cols - 1
        while l <= r:
            mid = (l + r) // 2
            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return False