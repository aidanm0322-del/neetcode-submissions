class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        notepad = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in notepad:
                return [notepad[need],i]
            notepad[num] = i 


        