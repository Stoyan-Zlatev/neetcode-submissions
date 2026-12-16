class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        def dfs(index, path, curr):
            if curr == target:
                res.append(path.copy())
                return

            if index >= len(candidates) or curr > target:
                return


            path.append(candidates[index])
            dfs(index+1, path, curr + candidates[index])
            path.pop()

            next_index = index + 1
            while next_index < len(candidates)  and candidates[next_index - 1] ==  candidates[next_index]:
                next_index += 1

            dfs(next_index, path, curr)

        dfs(0,[],0)
        return res