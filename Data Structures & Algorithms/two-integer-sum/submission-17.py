class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        twoSum = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in twoSum:
                print(twoSum)
                return [twoSum[diff], i]

            twoSum[nums[i]] = i

      