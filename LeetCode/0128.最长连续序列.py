# class Solution:
#     def longestConsecutive(self, nums: list[int]) -> int:
#         #思路：1.先把给出的数字序列排序 2.遍历序列，由小到大判断是否连续，如果连续则计数加一，否则清零，统计连续数。
#         #思路问题：sort()时间复杂度为O(nlogn)，所以整体时间复杂度为O(nlogn)超出时间限制
#         nums.sort()
#         max_count = 0
#         count = 1
#         for i in range(len(nums)-1):
#             print(i)
#             if nums[i+1] == nums[i] + 1:
#                 count += 1
#             else:
#                 max_count = max(max_count, count)
#                 count = 1
#         return max_count

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        #思路：1判断当前元素是否为连续序列的开始元素
        #     2如果是开始元素则计数，如果不是则跳过
        #思路问题：Python 中 x in list 是从头到尾逐个比对，单次是 (O(n))。你的外层 for 有 n 个元素，
        # 每个元素都要做一次 num-1 in nums，这就已经是 (O(n^2))；while 里每次又 in 一次。所以实际复杂度远不是 O(n)，

        max_count = 0
        nums = set(nums)  #把列表转为集合并去重
        for num in nums:
            if num-1 in nums:  #不是开始元素 转为集合后 num-1 in nums的时间复杂度为O(1)
                continue
            else:
                count = 1
                while num+1 in nums:
                    count += 1
                    num += 1
                max_count = max(max_count, count)  #每个起点都更新max_count
        return max_count

if __name__ == '__main__':
    solution = Solution()
    print(solution.longestConsecutive([100,4,200,1,3,2]))

