class Solution:
    def isPalindrome(self, s: str) -> bool:
        begin_pointer, end_pointer = 0, len(s) - 1

        while begin_pointer < end_pointer:
            while begin_pointer < end_pointer and not self.alphaNum(s[begin_pointer]):
                begin_pointer += 1
            while end_pointer > begin_pointer and not self.alphaNum(s[end_pointer]):
                end_pointer -= 1
            if s[begin_pointer].lower() != s[end_pointer].lower():
                return False
            begin_pointer, end_pointer = begin_pointer + 1, end_pointer - 1
        return True

    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))