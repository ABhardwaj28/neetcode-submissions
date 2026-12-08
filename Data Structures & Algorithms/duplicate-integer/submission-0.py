class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                pass
            else:
                seen.add(i)

        if len(seen) == len(nums):
            return False
        else:
            return True