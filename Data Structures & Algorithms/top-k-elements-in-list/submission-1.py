class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for i in nums:
            if i not in hashmap:
                hashmap[i] = 1
            else:
                hashmap[i] += 1

        hashmap = dict(sorted(hashmap.items(), key=lambda hashmap: hashmap[1], reverse=True))
        jv = list(hashmap.keys())
        n = []
        for i in range(k):
            n.append(jv[i])

        return n