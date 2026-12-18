class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        digits_map = {'2': "abc", '3': "def", '4': "ghi", '5': "jkl", 
        '6': "mno", '7': "pqrs", '8': "tuv", '9': "wxyz"}


        res = []
        def backtrack(path, index):
            if len(path) == len(digits):
                res.append(path)
                return

            for letter in digits_map[digits[index]]:
                backtrack(path + letter, index + 1)

        backtrack('',0)
        return res