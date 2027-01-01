class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums = sorted(nums)
        current = 0

        while current != len(nums):
            left = current + 1
            right = len(nums) - 1

            while left < right:
                sum_3 = nums[current] + nums[left] + nums[right]

                if sum_3 == 0:
                    triplet = sorted([nums[current],nums[left],nums[right]])
                    if triplet not in result:
                        result.append(triplet)

                    left += 1
                    right -= 1

                elif sum_3 < 0:
                    left += 1

                elif sum_3 > 0:
                    right -= 1

            current += 1

        return result