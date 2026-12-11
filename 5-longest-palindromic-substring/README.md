# 5. Longest Palindromic Substring

**Difficulty:** Medium · **Topics:** Two Pointers, String, Dynamic Programming · [Problem on LeetCode](https://leetcode.com/problems/longest-palindromic-substring/)

## Problem

Return the longest substring of `s` that reads the same forwards and backwards. `"babad"` → `"bab"`, `"cbbd"` → `"bb"`.

## Approach: expand around every centre

Every palindrome has a centre: a character for odd lengths, a gap between two characters for even ones. Try every centre, step outwards while both ends match, and keep the longest.

```python
longest_palindrom = ""

def expand(left: int, right: int) -> str:
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return s[left + 1 : right]           # the last step went one too far

for i in range(len(s)):
    odd = expand(i, i)
    even = expand(i, i + 1)
    longest_palindrom = max(longest_palindrom, odd, even, key=len)

return longest_palindrom
```

## Complexity

- **Time:** O(n²): 2n − 1 centres, each expanding up to O(n). Checking every substring with the 125 method would be O(n³).
- **Space:** O(n) for the slices; returning indexes instead would make it O(1)

## What I learned

- **Every position is a centre, not just the middle of the string.** I first thought of starting from the string's middle, but the longest palindrome can sit anywhere. Every palindrome has exactly one centre, and trying all 2n − 1 of them is guaranteed to find it.
- **`left` and `right` are indexes, not characters.** Positions are what let you step outwards and slice at the end. (And `s[0]` is the first character, not `s[1]`.)
- **Check the bounds, not the characters.** My first loop was `while s[left] and s[right]`: a character is always truthy, and `s[-1]` quietly wraps to the end. Bounds first, then compare.
- **Put the comparison in the `while` condition.** Inside, a mismatch moved nothing, and the loop never ended.
- **No recursion needed to "go back to the start".** A `for` loop over the centres, and a helper that sets its own `left` and `right` from its arguments, start every centre fresh.
- **Keep the best, don't overwrite it.** My version replaced the answer with each centre's winner, so it returned whatever the last centre found.
- **`max(..., key=len)`** compares by length instead of alphabetically and returns the winning item itself. `min` and `sorted` take `key` the same way.
- **This one needed seeing.** I built a debugger with Claude on strings of 21 to 26 characters, with the centre, the L and R pointers, why each expansion stops, and the best so far.

## Alternative

Manacher's algorithm is O(n), reusing palindromes already found, but it's well beyond what interviews usually expect.
