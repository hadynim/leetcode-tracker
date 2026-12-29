# SOLUTION 1 (AI)

class Solution1:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        sorted_nums = sorted(nums)
        answer = []
        base = 0

        # Stop when fewer than 3 elements remain
        while base < len(sorted_nums) - 2:
            # Skip duplicate `base` values (after processing the first occurrence)
            if base > 0 and sorted_nums[base] == sorted_nums[base - 1]:
                base += 1
                continue

            left = base + 1
            right = len(sorted_nums) - 1

            while left < right:
                total = sorted_nums[base] + sorted_nums[left] + sorted_nums[right]

                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    answer.append([sorted_nums[base], sorted_nums[left], sorted_nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate values for `left` and `right` so we don't add identical triplets
                    while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                        left += 1
                    while left < right and sorted_nums[right] == sorted_nums[right + 1]:
                        right -= 1

            base += 1

        return answer

# SOLUTION 2 (NEETCODE)

class Solution2:
    def threeSum(self, nums: list[int]):
        sorted_nums = sorted(nums)
        answer = []

        for base, base_value in enumerate(sorted_nums):
            if base_value == sorted_nums[base - 1] and base > 0:
                base += 1
                continue

            left, right = base + 1, len(sorted_nums) - 1

            while left < right:
                three_sum = base_value + sorted_nums[left] + sorted_nums[right]

                if three_sum > 0:
                    right -= 1
                elif three_sum < 0:
                    left += 1
                else:
                    answer.append([base_value, sorted_nums[left], sorted_nums[right]])

                    left += 1
                    while sorted_nums[left] == sorted_nums[left - 1] and left < right:
                        left += 1

        return answer