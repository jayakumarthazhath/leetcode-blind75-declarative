from functools import reduce

class Solution(object):
    def longest_palindrome(self, s):
        p = [
            s[i:i+j+1]  if s[i:i+j+1] == s[-(len(s)-(i+j)):-((len(s)-i)+1):-1] else ""
            for i, c in enumerate(s[:-1])
            for j, _ in enumerate(s[i + 1:], start=1) if _ == c
        ]
        lp = reduce(lambda x, y: y if len(x) > len(y) else x, p)
        return lp

if __name__ == '__main__':
    s = Solution()
    print(s.longest_palindrome("babad"))


