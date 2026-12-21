class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        for n, c in Counter(nums).items(): buckets[c].append(n)
        return [n for b in reversed(buckets) for n in b][:k]