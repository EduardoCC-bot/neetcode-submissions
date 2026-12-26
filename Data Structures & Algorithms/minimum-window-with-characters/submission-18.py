class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        t_map = defaultdict(int)
        window  = defaultdict(int)
        for c in t:
            t_map[c] += 1
        

        have, need = 0, len(t_map)
        res, reslen = [-1, -1], float('inf')
        i = 0

        for j in range(len(s)):
            c = s[j]
            window[c] += 1 

            if c in t_map and window[c] == t_map[c]:
                have += 1
            
            while have == need:
                if (j - i + 1) < reslen:
                    res = [i, j]
                    reslen = j - i + 1
                
                window[s[i]] -= 1
                if s[i] in t_map and  window[s[i]] < t_map[s[i]]:
                    have -= 1
                i += 1
        l, r = res
        return s[l :r + 1] if reslen != float('inf') else ""
            
