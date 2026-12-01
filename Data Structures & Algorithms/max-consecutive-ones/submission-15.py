class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        k = 0
        j = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                j += 1
            if nums[i] == 0:
                if k < j:
                    k = j
                    j = 0
                else:
                    j = 0
        if k < j:
            k = j
            j = 0
        else:
            j = 0
        return k
        