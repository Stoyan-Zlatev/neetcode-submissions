class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def dfs(path, stack, opening):
            if len(path) == (n*2) and not stack:
                result.append(path[:])
                return

            if opening < n:
                stack.append('(')
                dfs(path + '(', stack, opening + 1)
                stack.pop()
            if stack:
                stack.pop()
                dfs(path + ')', stack, opening)
                stack.append('(')

        dfs("", [], 0)
        return result