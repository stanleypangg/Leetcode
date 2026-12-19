class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # p1 -> s, p2 -> words, p3 -> word
        p1 = p2 = p3 = 0

        while p1 < len(s) and p2 < len(words) and s[p1] == words[p2][p3]:
            p1 += 1

            if p3 + 1 == len(words[p2]):
                p2 += 1
                p3 = 0
            else:
                p3 += 1
        
        return p1 == len(s) and p3 == 0