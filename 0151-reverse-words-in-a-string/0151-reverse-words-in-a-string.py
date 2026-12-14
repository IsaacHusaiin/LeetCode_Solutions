class Solution:
    def reverseWords(self, s: str) -> str:
        n = len(s)
        left = 0
        right = n-1
        chars= []

        while left <= right and s[left] == " ":
            left+=1 
        while left <= right and s[right] == " ":
            right-=1

        for i in range(left, right+1):
            if s[i]!= " ":
                chars.append(s[i])
            else:
                if chars[-1] != " ":
                    chars.append(" ")
        def reverse(l,r):
            while l<r:
                chars[l],chars[r]= chars[r],chars[l]
                l+=1
                r-=1

        reverse(0, len(chars) - 1)
        start =0
        for end in range(len(chars) + 1):
            if end == len(chars) or chars[end] == " ":
                reverse(start, end -1)
                start =end +1
        return "".join(chars)
        

        
        
        
        