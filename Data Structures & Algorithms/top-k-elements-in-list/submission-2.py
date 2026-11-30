class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cts = Counter(nums)
        return sorted(cts, key=cts.get, reverse=True)[:k]
        
        