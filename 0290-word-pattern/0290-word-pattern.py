class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        words = s.split() 
        if len(words) != len(pattern):
            return False

        mapping = {}
        seen= set()

        for ch, word in zip(pattern,words):
            if ch in mapping:
                if mapping[ch]!= word:
                    return False
            else:
                if word in seen:
                    return False
                mapping[ch]= word
                seen.add(word)
        return True
            