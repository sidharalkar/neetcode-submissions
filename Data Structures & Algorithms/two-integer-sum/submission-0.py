class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {} # number:index
        for i, num in enumerate(nums):
            numberNeeded = target - num
            if numberNeeded in hashmap:
                return [hashmap[numberNeeded], i]
            hashmap[num] = i

        