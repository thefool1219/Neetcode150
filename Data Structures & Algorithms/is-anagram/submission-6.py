class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count = [0] * 26

        for i in range(len(s)):
            currentS = ord(s[i]) - ord('a')
            currentT = ord(t[i]) - ord('a')

            count[currentS] += 1 
            count[currentT] -= 1 
        

        for j in range(len(count)):
            if count[j] != 0 :
                return False 
        
        return True 