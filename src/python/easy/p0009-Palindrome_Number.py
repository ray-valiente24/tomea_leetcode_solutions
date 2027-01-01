class Solution(object):
    def isPalindrome(self, x):
        
        string_x = str(x)
        reverse_x = string_x[::-1]

        if string_x == reverse_x:  # noqa: SIM103
            return True
        else:
            return False
