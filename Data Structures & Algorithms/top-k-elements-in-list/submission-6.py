class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        recommended time and space: O(n)

        step:
            1. go through nums and create a dictionary of counts O(n)
            2. go through again with bucket sort -> index = count, value = numbers O(n)
            3. go through buckets backwards appending numbers into res list O(n)
            4. when len(res) == k then return the list of numbers.

            final time and space = O(n)

        '''
        counts = {}
        for n in nums:
            counts[n] = counts.get(n, 0) + 1 
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in counts.items():
            buckets[count].append(num)

        res = []

        for count in range(len(buckets) - 1, 0, -1): # going backwards through buckets
            for num in buckets[count]: # could have multiple nums with same count
                res.append(num)
                if len(res) == k: return res



        