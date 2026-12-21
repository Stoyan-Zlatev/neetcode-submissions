class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_palindrome(s):
            l, r = 0, len(s) - 1
            while l < r:
                if not s[l] == s[r]:
                    return False
                l+=1
                r-=1
            return True

        result = []
        def dfs(subsets, start):
            if start == len(s):
                result.append(subsets[:])
                return

            for end in range(start, len(s)):
                curr_set = s[start:end+1]
                subsets.append(curr_set)
                if is_palindrome(curr_set):
                    dfs(subsets,end+1)
                subsets.pop()

        dfs([], 0)
        return result

            