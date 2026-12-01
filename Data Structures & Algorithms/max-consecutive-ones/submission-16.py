class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        k = 0
        j = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                j += 1
            if nums[i] == 0:
                k = max(k, j)
                j = 0
        k = max(k, j)
        return k
        