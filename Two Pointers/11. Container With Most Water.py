# SOLUTION 1 (WRONG)

class Solution1:
    def maxArea(self, height: list[int]):
        output = 0
        left = 0
        right = len(height) - 1

        left1, right1 = 0, 0


        while left < right:
            output = max(output, (min(height[left], height[right] * (right - left))))

            

            if height[left1] > height[left]:
                left = left1
                left1 += 1      
            if height[right1] > height[right]:
                right = right1
                right1 -= 1

        return output

# SOLUTION 2 ()

class Solution2:
    def maxArea(self, height: list[int]):
        answer = 0
        left, right = 0, len(height) - 1

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            answer = max(answer, area)

            if height[left] > height[right]:
                right -= 1
            else:
                left += 1

        return answer

