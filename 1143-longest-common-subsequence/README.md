# 1143. Longest Common Subsequence

**Difficulty:** Medium · **Topics:** String, Dynamic Programming · [Problem on LeetCode](https://leetcode.com/problems/longest-common-subsequence/)

## Problem

Return the length of the longest sequence of characters that appears in both strings, in order but not necessarily next to each other. `"abcde"`, `"ace"` → 3.

## Approach: a 2D table of prefixes

`table[i][j]` is the answer for the first `i` characters of `text1` and the first `j` of `text2`. An extra row and column stand for the empty prefix, and stay 0.

- **Last characters the same:** that character can end the common subsequence: the diagonal, plus 1.
- **Different:** at least one of them isn't used: the larger of dropping either one, above or left.

```python
table = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]
for i in range(1, len(text1) + 1):
    for j in range(1, len(text2) + 1):
        if text1[i - 1] == text2[j - 1]:
            table[i][j] = table[i - 1][j - 1] + 1
        else:
            table[i][j] = max(table[i - 1][j], table[i][j - 1])
return table[-1][-1]
```

```
        ""  a  c  e
   ""    0  0  0  0
   a     0  1  1  1
   b     0  1  1  1
   c     0  1  2  2
   d     0  1  2  2
   e     0  1  2  3
```

## Complexity

- **Time:** O(m · n), one cell per pair of prefixes
- **Space:** O(m · n); each row only needs the one above it, so it could be O(n)

## What I learned

- **`dp` stands for dynamic programming**: just the usual name for the table. A descriptive name works as well.
- **A "first `i` items" table needs `len + 1` rows and columns**, as in 139 and 322, and cell `i`'s last character is `text1[i - 1]`.
- **The same three neighbours as 62 Unique Paths**, with different rules: a match moves diagonally and adds 1; a mismatch takes the better of above and left.
- **`for i in len(text1)` fails**: a number isn't iterable. It needs `range(1, len(text1) + 1)`.
- **`text2(j - 1)` tries to call the string**; indexing uses square brackets.
