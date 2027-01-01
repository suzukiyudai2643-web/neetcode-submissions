class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sublist = {}
        Alphabet = "abcdefghijklmnopqrstuvwxyz"
        for i in range(len(strs)):
            counts = []
            for j in range(len(Alphabet)):
                counts.append(strs[i].count(Alphabet[j]))
            key = tuple(counts)
            if key not in sublist:
                sublist[key] = []
            sublist[key].append(strs[i])
        return list(sublist.values())