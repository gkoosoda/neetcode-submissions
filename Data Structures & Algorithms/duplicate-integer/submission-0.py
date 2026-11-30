class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_no_duplicate = list(set(nums))
        if len(nums) != len(nums_no_duplicate):
            return True
        else:
            return False