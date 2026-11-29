# 1946. Largest Number After Mutating Substring
# You are given a string num, which represents a large integer. You are also given a 0-indexed integer array change of length 10 that maps each digit 0-9 to another digit. More formally, digit d maps to digit change[d].
# You may choose to mutate a single substring of num. To mutate a substring, replace each digit num[i] with the digit it maps to in change (i.e. replace num[i] with change[num[i]]).
# Return a string representing the largest possible integer after mutating (or choosing not to) a single substring of num.
# A substring is a contiguous sequence of characters within the string.

class Solution:
    def maximumNumber(self, num: str, change: list[int]) -> str:
        max_num = ""
        building_substr = False
        n = len(num)
        i = 0
        while i < n:
            digit_str = num[i]
            digit_int = int(digit_str)
            sub_digit = change[digit_int]
            if sub_digit > digit_int:
                max_num += str(sub_digit)
                building_substr = True
            elif not building_substr or sub_digit == digit_int:
                max_num += digit_str
            else:
                break
            i += 1
        remainder = num[i:]
        return max_num + remainder

s = Solution()
print(s.maximumNumber("0123456789", [1,1,8,1,1,1,1,1,1,1]))