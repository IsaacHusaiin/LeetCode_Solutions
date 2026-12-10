class Solution:
    def candy(self, ratings: list[int]) -> int:
        candy = [1] * len(ratings)
        n = len(ratings)

        for i in range(1, n):
            if ratings[i] > ratings[i-1]:
                candy[i] = candy[i-1] + 1
        for i in range(n-2,-1,-1):
            if ratings[i] > ratings[i+1]:
                candy[i] = max(candy[i], candy[i+1]+1)
        return sum(candy)