class Solution:
    def isPalindrome(self, s: str) -> bool:
        ans = ''.join(ch.lower() for ch in s if ch.isalnum())
        return ans == ans[::-1]
        