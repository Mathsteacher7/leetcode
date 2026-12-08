def longestPalindrome(s: str) -> str:
    longest_palindrom = ""

    def expand(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1 : right]

    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        longest_palindrom = max(longest_palindrom, odd, even, key=len)

    return longest_palindrom
