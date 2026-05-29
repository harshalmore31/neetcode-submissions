class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cons = 0
        max_cons = 0

        for i in nums:
            if i == 1:
                cons += 1
            else:
                cons = 0
            if cons > max_cons:
                max_cons = cons

        return max_cons