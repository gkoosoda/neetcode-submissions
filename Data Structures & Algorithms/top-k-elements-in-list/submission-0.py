class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        best =[]
        for item in nums:
            freq[item] = freq.get(item, 0) + 1
        for _ in range(k):
            max_key = max(freq,key=freq.get)
            del freq[max_key]
            best.append(max_key)
        return best