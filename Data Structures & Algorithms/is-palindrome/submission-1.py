class Solution:
    def isPalindrome(self, s: str) -> bool:
        begin_pointer, end_pointer = 0, len(s) - 1

        while begin_pointer < end_pointer:
            if s[begin_pointer].isalnum() and s[end_pointer].isalnum():    
                if s[begin_pointer].lower() != s[end_pointer].lower():
                    return False
                begin_pointer += 1
                end_pointer -= 1
            elif s[begin_pointer].isalnum():
                end_pointer -= 1
            elif s[end_pointer].isalnum():
                begin_pointer += 1
            else:
                end_pointer -= 1
                begin_pointer += 1
            
        return True
