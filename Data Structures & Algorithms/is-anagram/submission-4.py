class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        countA = dict()
        countB = dict()
        for i in s :
            countA[i] = countA.get(i , 0) + 1 

        for i in t:
            countB[i] = countB.get(i,0) + 1 
        

        return countA == countB
        
        
