class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        seen = {}
        res = 0

        maxf = 0
        for right in range(len(s)):
            seen[s[right]] = 1 + seen.get(s[right], 0)

            maxf = max(maxf, seen[s[right]])

            if (right - left + 1) - maxf > k:
                seen[s[left]] -= 1
                left += 1
            
            res = max(res, right - left + 1)

        return res
