class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        result = []

        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in nums[i+1:]:
                result = [i, nums[i+1:].index(remainder) + i + 1]
                break
        return result

