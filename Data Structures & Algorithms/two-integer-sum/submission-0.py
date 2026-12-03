class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            hashmap[nums[i]] = i

        for i in range(len(nums)):
            aim = target - nums[i]

            if aim in hashmap and hashmap[aim] != i:
                return [i, hashmap[aim]]
        return None