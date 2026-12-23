class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        counts = {}
        for n in nums:
            counts[n] = counts.get(n, 0) + 1

        nums = sorted(list(set(nums)))
        one, two = 0, 0
        
        for i in range(len(nums)):
            curr = nums[i] * counts[nums[i]]
            #cant use two and curr
            if i > 0 and nums[i] == nums[i - 1] + 1:
                temp = two
                two = max(curr + one, two) 
                one = temp
            else:
                temp = two
                two = curr + two
                one = temp

        return two
