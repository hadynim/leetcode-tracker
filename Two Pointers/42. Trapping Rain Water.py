# SOLUTION 1: Time Complexity -> O(n) & Space Complexity -> O(n)

class Solution1:
    def trap(self, height: list[int]):
        max_left = [0] * len(height)
        max_right = [0] * len(height)
        answer = 0 

        previous_max = height[0]
        current_max = height[0]

        for i in range(len(height)):
            if i == 0:
                continue

            current_max = height[i]
            max_left[i] = previous_max
            previous_max = max(current_max, previous_max)
            

        current_max = height[len(height) - 1]
        previous_max = height[len(height) - 1]

        for i in range(len(height) - 1, -1, -1):
            if i == len(height) - 1:
                continue

            current_max = height[i]
            max_right[i] = previous_max
            previous_max = max(current_max, previous_max)

        for i in range(len(height)):
            value = min(max_left[i], max_right[i]) - height[i]
            if value > 0:
                answer += value

        return answer


# SOLUTION 2: Time Complexity -> O(n) & Space Complexity -> O(1)

class Solution2:
    def trap(self, height: list[int]) -> int:
        if not height:
            return 0

        left, right = 0, len(height) - 1
        max_left, max_right = height[left], height[right]
        answer = 0

        while left < right:
            if max_left < max_right:
                left += 1
                max_left = max(max_left, height[left])
                answer += max_left - height[left]
            else:
                right -= 1
                max_right = max(max_right, height[right])
                answer += max_right - height[right]

        return answer

                


            