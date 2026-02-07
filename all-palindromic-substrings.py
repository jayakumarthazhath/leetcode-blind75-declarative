class Solution(object):
    def all_palindromic_substrings(self, s):

        slices = [s[j: j + i] for i in range(1, len(s) + 1) for j in range(len(s) - i + 1)]
        p = list(filter(lambda x: x if len(x) == 1 or x == x[-1::-1] else None, slices))
        return p

if __name__ == "__main__":
    s = Solution()
    print(s.all_palindromic_substrings("abcaaaa"))