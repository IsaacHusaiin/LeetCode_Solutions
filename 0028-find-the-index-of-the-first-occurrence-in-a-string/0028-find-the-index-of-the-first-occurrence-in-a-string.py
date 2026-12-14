class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        # build the LPS table for needle
        lps = [0] * len(needle)
        length = 0  # length of the previous longest prefix-suffix
        i = 1
        while i < len(needle):
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length > 0:
                length = lps[length - 1]  # fall back and retry
            else:
                lps[i] = 0
                i += 1
        # search: i = haystack index, j = chars of needle matched
        i = 0
        j = 0
        while i < len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                if j == len(needle):      # whole needle matched
                    return i - j
            elif j > 0:
                j = lps[j - 1]            # fall back, i does not move
            else:
                i += 1
        return -1