class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        l = 0
        n = len(s)
        res = []
        
        while l < n:
            end = l 
            seen = {s[l]}
            pot = {s[l]}
            for r in range(l,n):
                pot.add(s[r])
                if s[r] in seen:
                    seen = pot.copy()
                    end = r
                
            res.append(end-l+1)
            l = end + 1
            
        return res 



