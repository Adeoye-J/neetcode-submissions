class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        result = {}

        for i, num in enumerate(nums):
            remainder = target - num
            if remainder in result:
                return [result[remainder], i]
            result[num] = i
