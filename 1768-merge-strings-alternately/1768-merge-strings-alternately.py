class Solution(object):
    def mergeAlternately(self, word1, word2):
        merge = ""
        slice = min(len(word1), len(word2))
        for i in range(slice):
            merge += word1[i]
            merge += word2[i] 
        if len(word1) > len(word2):
            return merge + word1[slice:]
        else:
            return merge + word2[slice:]
