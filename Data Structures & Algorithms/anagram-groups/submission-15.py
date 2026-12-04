class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_dict = defaultdict(list)

        for w in strs:
            count = [0] * 26
            for s in w:
                count[ord('a') - ord(s)] += 1
            freq_dict[tuple(count)].append(w)
        
        return list(freq_dict.values())

