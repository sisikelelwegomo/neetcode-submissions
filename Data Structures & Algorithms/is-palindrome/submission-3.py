class Solution:
    def isPalindrome(self, s: str) -> bool:
        #keep only alphanumeric chars , all lovercase
        clean = "".join(c.lower() for c in s if c.isalnum())
        #A plandriome equeals its reverse
        return clean == clean[::-1]