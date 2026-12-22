class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
            {
                1 : 1
                2 : 2
                3 : 3
            }

        """
        count = {}
        freq = [ [] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, cnt in count.items():
            freq[cnt].append(n)

        res = []
        for i in range(len(freq) - 1, -1, -1):
            while freq[i]:
                res.append(freq[i].pop())
                if len(res) == k:
                    return res
                

