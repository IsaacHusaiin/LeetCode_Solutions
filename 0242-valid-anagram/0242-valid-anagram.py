class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        count_chars_s ={}
        count_chars_t={}

        for char in s:
            count_chars_s[char] = count_chars_s.get(char,0)+1
        for char in t:
            count_chars_t[char] = count_chars_t.get(char,0)+1
        return count_chars_s == count_chars_t