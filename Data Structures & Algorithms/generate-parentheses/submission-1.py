class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def dfs(path, closing, opening):
            if len(path) == (n*2) and opening == closing:
                result.append(path[:])
                return

            if opening < n:
                dfs(path + '(', closing, opening + 1)
            if closing < opening:
                dfs(path + ')', closing + 1, opening)

        dfs("", 0, 0)
        return result