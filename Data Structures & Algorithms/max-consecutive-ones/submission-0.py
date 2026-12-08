class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cons = 0
        l = []
        for i in nums:
            if i == 1:
                cons += 1
            else:
                l.append(cons)
                cons = 0
        l.append(cons)
        counter = max(l)
        return counter