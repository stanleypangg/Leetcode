class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        VOWELS = 'aeiou'
        window = {v: 0 for v in VOWELS}

        res = l = 0
        for r, c in enumerate(word):
            if c not in 'aeiou':
                window = {v: 0 for v in VOWELS}
                continue
            
            if all(window[v] == 0 for v in VOWELS):
                l = start = r
            
            window[c] += 1
            while all(window[v] > 0 for v in VOWELS) and window[word[l]] > 1:
                window[word[l]] -= 1
                l += 1
            
            if all(window[v] > 0 for v in VOWELS):
                res += l - start + 1
        
        return res