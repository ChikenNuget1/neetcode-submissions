class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(numbers)):
            hashmap[numbers[i]] = i

        for i in range(len(numbers)):
            aim = target - numbers[i]

            if aim in hashmap and hashmap[aim] != i:
                return [i + 1, hashmap[aim] + 1]
        return None