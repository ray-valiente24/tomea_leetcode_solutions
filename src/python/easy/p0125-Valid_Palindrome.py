import string


class Solution:
    def isPalindrome(self, s: str) -> bool:

        ripped_str = s.translate(str.maketrans("", "", string.punctuation + " ")) # All punctuations
        decap_str = ripped_str.lower()

        possible_palindrome = decap_str[::-1]

        if decap_str == possible_palindrome:  # noqa: SIM103
            return True
        else:
            return False
        
        