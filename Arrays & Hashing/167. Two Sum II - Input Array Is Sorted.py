class Solution:
    def twoSum(self, numbers: list[int], target: int):
        answer = [1] * 2
        left = 0
        right = len(numbers) - 1
        while(left < right):
            if numbers[left] + numbers[right] == target:
                answer[0] = left + 1
                answer[1] = right + 1
                return answer

            while numbers[left] + numbers[right] > target:
                right -= 1

            while numbers[left] + numbers[right] < target:
                left += 1