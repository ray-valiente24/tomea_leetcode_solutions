class Solution:
    def addBinary(self, a: str, b: str) -> str:

        num_total = int(a, 2) + int(b, 2)
        answer_str = bin(num_total)[2:]

        return answer_str
