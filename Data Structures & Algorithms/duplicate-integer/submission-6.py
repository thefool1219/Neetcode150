class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        distinct = set()

        for i in nums :
            if i not in distinct:
                distinct.add(i)

            else:
                return True
        
        return False