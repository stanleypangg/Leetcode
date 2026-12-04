class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hashmap = {}
        seen = set()

        for char_s, char_t in zip(s, t):
            if char_s not in hashmap:
                if char_t in seen:
                    return False
                hashmap[char_s] = char_t
                seen.add(char_t)
            elif hashmap[char_s] != char_t:
                return False
        
        return True