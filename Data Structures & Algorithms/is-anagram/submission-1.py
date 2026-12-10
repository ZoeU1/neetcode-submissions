class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = {}
        hash2 = {}
        if len(s)!= len(t):
            return False
        
        for i in range(len(s)):
            hash[s[i]] = 1 + hash.get(s[i], 0)
            hash2[t[i]] = 1 + hash2.get(t[i], 0)

        return hash == hash2
           
    

        
      