class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = [i for i in range(n)]
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
        
        for u, v in pairs:
            union(u, v)
        
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        
        res = [0] * n

        for group in groups.values():
            idx = sorted(group)
            chars = sorted(s[i] for i in group)

            for i, c in zip(idx, chars):
                res[i] = c
        
        return ''.join(res)