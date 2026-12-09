class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n= len(citations)
        bucket = ([0]*(n+1))
     

        for c in citations: 
            if c >= n:
                bucket[n]+=1
            else:
                bucket[c]+=1
        
        total = 0
        for c in range(n, -1, -1):
            total += bucket[c]
            if total>= c:
                return c
        return 0





        