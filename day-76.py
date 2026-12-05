
class Solution:
    def convert(self, s, n):
        
        if n == 1:
            return s

        rows = [""] * n
        
        current_row = 0
        direction = 1

        for char in s:
            
            rows[current_row] += char

            if current_row == 0:
                direction = 1

            elif current_row == n - 1:
                direction = -1

            current_row += direction

        return "".join(rows)
