class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        current = 0
        result = []

        while current < len(nums):
            left = current + 1
            right = len(nums) - 1

            while left < right:
                sum_of_nums = nums[left] + nums[right] + nums[current]

                if sum_of_nums == 0:
                    triplet = [nums[left], nums[right], nums[current]]
                    if triplet not in result:
                        result.append(triplet)
                    left += 1
                    right -= 1

                elif sum_of_nums < 0:
                    left += 1

                elif sum_of_nums > 0:
                    right -= 1

            current += 1


        return result