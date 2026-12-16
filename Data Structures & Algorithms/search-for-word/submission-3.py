class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ## Track character by character for the sequence and return True if the index == len(word) - meaning we found all necessary characters in the exact sequence
        
        if not word:
            return True
        m, n = len(board), len(board[0])
        if m * n < len(word):
            return False

        directions = ((1,0), (-1,0), (0,1), (0,-1))
        def check(r,c,index):
            if index == len(word):
                return True
            if r < 0 or c < 0 or r >= m or c >= n or not board[r][c] == word[index]:
                return False

            saved = board[r][c]
            board[r][c] = '#'

            for dr, dc in directions:
                nr, nc = dr + r, dc + c
                if check(nr,nc,index + 1):
                    return True
            
            board[r][c] = saved
            return False
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0] and check(r,c,0):
                    return True

        return False