class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        most_freq = []
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen[nums[i]] = 0
            seen[nums[i]] += 1
        ordered = sorted(seen, key = seen.get, reverse = True)
        return ordered[:k]
        
