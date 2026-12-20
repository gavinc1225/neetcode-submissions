from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #turn each string into a key = sort chars in alph order.
        # return values of each dictionary key

        anagrams = defaultdict(list)

        for s in strs:
            key = "".join(sorted(s))
            anagrams[key].append(s)
        
        return list(anagrams.values())