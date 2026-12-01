class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        if len(word) < 5:
            return 0

        VOWELS = 'aeiou'
        freq = {}
        res = l = start = 0

        for r, c in enumerate(word):
            if c not in VOWELS:
                freq.clear()
                l = start = r + 1
                continue
            
            if c in VOWELS:
                freq[c] = freq.get(c, 0) + 1
            
            while len(freq) == 5:
                freq[word[l]] -= 1
                if freq[word[l]] == 0:
                    del freq[word[l]]
                
                l += 1
            
            res += l - start
        
        return res