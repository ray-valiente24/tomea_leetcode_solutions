class Solution:
    def reverse(self, x: int) -> int:

        stringed_x = str(x)

        if stringed_x.startswith('-'):
            stringed_x = stringed_x.removeprefix('-')
            stringed_x = stringed_x[::-1]

            if len(stringed_x) > 10 or (len(stringed_x) == 10 and stringed_x > "2147483648"):
                            return 0

            pos_int = int(stringed_x)
            final_num = 0 - pos_int
            return final_num
        else:
            stringed_x = stringed_x[::-1]

            if len(stringed_x) > 10 or (len(stringed_x) == 10 and stringed_x > "2147483647"):
                return 0
            
            return int(stringed_x)

