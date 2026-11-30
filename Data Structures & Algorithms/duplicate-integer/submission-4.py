class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = list()
        for val in nums:
            if val in seen:
                return True
            seen.append(val)
        return False