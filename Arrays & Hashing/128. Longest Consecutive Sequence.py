# MY SOLUTION (WRONG):

# class Solution:
#     def longestConsecutive(self, nums: list[int]):
#         nums_set = set(nums)
#         length = 0
#         next_num = 0
#         max_length = 0
#         for i in range(len(nums)):
#             if (nums[i] - 1) in nums_set:
#                 continue
            
#             length += 1
#             next_num += 1
            
#             while(True):
#                 if (nums[i] + next_num) in nums_set:
#                     length += 1
#                     next_num += 1
#                 else:
#                     break

#             if length > max_length:
#                 max_length = length

#         return max_length


# NEETCODE SOLUTION:

class Solution:
    def longestConsecutive(self, nums: list[int]):
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            if (num - 1) not in nums_set:
                length = 0
                
                while (num + length) in nums_set:
                    length += 1

                longest = max(length, longest)

        return longest