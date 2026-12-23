# class Solution:
#     def productExceptSelf(self, nums: list[int]):
#         answer = [1] * len(nums)
#         for i in range(len(nums)):
#             for j in range(len(answer)):
#                 if i == j:
#                     continue
#                 answer[i] *= nums[j]

#         return answer

class Solution:
    def productExceptSelf(self, nums: list[int]):
        pre = 1
        post = 1
        answer = [1] * len(nums)

        for i in range(len(nums)):
            answer[i] = pre
            pre *= nums[i]

        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= post
            post *= nums[i]

        return answer