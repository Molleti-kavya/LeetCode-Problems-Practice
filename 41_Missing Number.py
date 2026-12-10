class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        xor1 = 0
        for i in range(n):
            xor1 = xor1 ^ i ^ nums[i]
        xor1 ^= n
        return xor1