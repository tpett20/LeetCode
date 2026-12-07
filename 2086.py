# 2086. Minimum Number of Food Buckets to Feed the Hamsters
# You are given a 0-indexed string hamsters where hamsters[i] is either:
# 'H' indicating that there is a hamster at index i, or
# '.' indicating that index i is empty.
# You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.
# Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count = 0
        n = len(hamsters)
        arr = list(hamsters)
        for i in range(n):
            curr = arr[i]
            if curr == "H":
                lt = arr[i - 1] if i > 0 else "H"
                rt = arr[i + 1] if i < n - 1 else "H"
                if curr == lt == rt:
                    return -1
                elif lt == "." and rt == "H":
                    arr[i - 1] = "F"
                    count += 1
                elif lt != "F":
                    arr[i + 1] = "F"
                    count += 1
        return count