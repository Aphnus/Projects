# 题目：两数之和
# 给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。
#
# 你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
#
# 你可以按任意顺序返回答案。


# 引入类型注解，List[int]表示一个整数列表，typing 是 Python 标准库中的一个模块，专门用来做类型提示（type hints
from typing import List


#思路：用哈希表存储已经遍历过的数及其索引，而不是每次都遍历一次数组。
class Solution:
	def twoSum(self, nums: List[int], target: int) -> List[int]:  # -> List[int]:强调输出类型，返回一个列表
		seen = {}
		# for i, num in enumerate(nums, start=1)指从1开始
		# enumerate(nums)返回一个enumerate对象,包含索引和值,默认从0开始
		for i, num in enumerate(nums):
			comp = target - num
			if comp in seen:
				return [seen[comp], i]
			seen[num] = i
		raise ValueError("No two sum solution")  #抛出一个错误



# from typing import List
#
# class Solution:
# 	def twoSum(self, nums: List[int], target: int) -> List[int]:
# 		seen = {}
# 		for i num in enumerate(nums):
# 			comp = target - num
# 			if comp in nums:
# 				return [i,]
