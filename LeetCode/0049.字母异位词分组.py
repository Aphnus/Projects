from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #思路：异位词排序后字母序列相同，所以把排序后的单词作为字典的key，
        #字典的value用来存这一组的所有单词，最后把所有的value输出

        #思路欠缺：没有想到把异位词按字母序列排序，只想到了将单词拆分后再插入到字典，这样每次需要判断单词是否在字典中，乱序字母判断麻烦。
        groups = {}  # 不要用 dict 当变量名，会覆盖内置的 dict 类型
        for word in strs:
            # 拆成字母 -> 排序 -> 拼回字符串，得到统一的key，如 "tea" -> "aet"
            key = "".join(sorted(word))
            # sorted(word)：把字符串拆成字符列表并升序排序，返回的是list，如"tea" → ['a', 'e', 't']。
            # sorted(iterable, key=None, reverse=False) iterable是可迭代对象，如字符串、列表、元组等，reverse是可选参数，表示是否降序。
            # "".join(...)：把排好序的字符列表拼回字符串"aet"。这一步不能省——列表不可哈希（unhashable），不能当字典key；字符串和元组才行。
            # 用分隔符“”把列表元素拼接成字符串。相关方法还有：
            # "-".join(map(str, [1, 2, 3]))  # '1-2-3'，数字列表转字符串再拼接
            # "".join(reversed("abc"))  # 'cba'，反转字符串
            # "".join(x for x in "hello" if x != "l")  # 'heo'，配合生成器过滤
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())  # groups.values() 是所有组的列表，转成 list 返回

# if __name__ == '__main__':
#     solution = Solution()
#     print(solution.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
