class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = strs[0]
        for word in strs[1:]:
            # keep cutting the end until it fits this word
            while not word.startswith(prefix):
                prefix = prefix[:-1]
        return prefix
