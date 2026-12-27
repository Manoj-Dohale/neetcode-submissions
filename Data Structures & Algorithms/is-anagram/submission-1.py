class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_map = [0]*26
        if len(s) < len(t):
            return self.isAnagram(t,s)
        for ch in s:
            freq_map[ord('a')-ord(ch)] += 1
        
        for ch in t:
            index = ord('a')-ord(ch)
            if freq_map[index] >0 :
                freq_map[index] -= 1
        # print(freq_map)
        return sum(freq_map) == 0
        