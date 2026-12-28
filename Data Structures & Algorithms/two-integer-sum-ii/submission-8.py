class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            if left == right:
                left += 1

            sum_of_num = numbers[left] + numbers[right]

            if sum_of_num == target:
                return [left+1,right+1]

            elif sum_of_num < target:
                left += 1

            else:
                right -= 1