class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash1 = {}
        for i in s:
            if i in hash1.keys():
                hash1[i] += 1
            else:
                hash1[i] = 1

        hash2 = {}
        for i in t:
            if i in hash2.keys():
                hash2[i] += 1
            else:
                hash2[i] = 1
        return hash1 == hash2