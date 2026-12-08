class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum()).lower()
        s_reverse = "".join(char for char in s[::-1] if char.isalnum()).lower()
            
        return s == s_reverse