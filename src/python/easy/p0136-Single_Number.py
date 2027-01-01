class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
        checked_nums = []

        for digit in nums:

            if digit in checked_nums:
                checked_nums.remove(digit)
            else:
                checked_nums.append(digit)
                

        return checked_nums[0]
        