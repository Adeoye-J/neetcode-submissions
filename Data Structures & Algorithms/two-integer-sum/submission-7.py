class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        result = []

        # We give the variable the first value in the array, then add it to the remaining ones by increasing index, once there's no match, we assign it the next value in the array

        for i in range(len(nums)):
            result.append(i)
            remainder = target - nums[i]
            if remainder in nums[i+1:]:
                result.append(nums[i+1:].index(remainder) + i + 1)
                break
            result = []
        return result

