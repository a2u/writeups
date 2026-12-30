class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        need = [0] * n
        opens = [0] * n
        for u, v in edges:
            need[v] |= 1 << u
            opens[u] |= 1 << v

        order = sorted(range(n), key=lambda i: score[i])
        dp = [-1] * (1 << n)
        dp[0] = 0

        for done in range(1 << n):
            if dp[done] == -1:
                continue
            pos = done.bit_count() + 1
            tried = []
            for i in order:
                if done & (1 << i):
                    continue
                if need[i] & done != need[i]:
                    continue
                if any(opens[i] & opens[j] == opens[i] for j in tried):
                    continue
                tried.append(i)
                new = done | (1 << i)
                dp[new] = max(dp[new], dp[done] + score[i] * pos)

        return dp[-1]
