class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashList = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in hashList:
                return [hashList[diff], i]
            hashList[num] = i
            
            