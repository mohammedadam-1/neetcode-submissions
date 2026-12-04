class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        s_map = {}
        t_map = {}
        if len(s) != len(t):
            return False
        for i in s:
            s_map[i] = s_map.get(i,0) + 1

        for j in t:
            t_map[j] = t_map.get(j,0) + 1

        
        for n in s:
            if n in t:
                if t_map[n] != s_map[n]:
                    return False                
            else:
                return False
        return True

solution = Solution()
solution.isAnagram("jar", "jam")