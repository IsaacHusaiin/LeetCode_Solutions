class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: 
            return ""
        strs.sort()
        first_word = strs[0]
        last_word= strs[-1]
        prefix =""

        for s in range(min(len(first_word),len(last_word))):
            if first_word[s] != last_word[s]:
                break
            prefix+=first_word[s]
        return prefix
