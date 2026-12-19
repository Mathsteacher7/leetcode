# 72. Edit Distance

**Difficulty:** Medium · **Topics:** String, Dynamic Programming · [Problem on LeetCode](https://leetcode.com/problems/edit-distance/)

## Problem

Return the fewest inserts, deletes and replaces that turn `word1` into `word2`. `"horse"` → `"ros"` is 3.

## Approach: the 1143 table, with different rules

`table[i][j]` is the fewest operations for the first `i` characters of `word1` and the first `j` of `word2`.

- **Edges:** turning `i` characters into nothing takes `i` deletes; turning nothing into `j` characters takes `j` inserts.
- **Last characters the same:** they need no operation, so copy the diagonal, with no `+ 1`.
- **Different:** one operation fixes the last character, and each leaves a smaller problem in a different neighbour:
  - **replace** → diagonal, `table[i - 1][j - 1]`
  - **delete** from `word1` → up, `table[i - 1][j]`
  - **insert** into `word1` → left, `table[i][j - 1]`

  Take the cheapest and add 1.

```python
table = [[0] * (len(word2) + 1) for _ in range(len(word1) + 1)]
for i in range(len(word1) + 1):
    table[i][0] = i
for j in range(len(word2) + 1):
    table[0][j] = j
for i in range(1, len(word1) + 1):
    for j in range(1, len(word2) + 1):
        if word1[i - 1] == word2[j - 1]:
            table[i][j] = table[i - 1][j - 1]
        else:
            table[i][j] = 1 + min(
                table[i - 1][j], table[i][j - 1], table[i - 1][j - 1]
            )
return table[-1][-1]
```

## Complexity

- **Time:** O(m · n)
- **Space:** O(m · n)

## What I learned

- **The LCS alone isn't enough.** I printed the 1143 table first, to see how many characters the words share. With only inserts and deletes, the cost would be `len1 + len2 − 2 × LCS`, which is 4 for `"horse"` and `"ros"`. A replace does a delete and an insert in one step, so the answer is 3.
- **The edges aren't 0 here.** In 1143 an empty prefix meant nothing in common; here it means `i` deletes or `j` inserts, so the first row and column are filled before the main loops.
- **A match costs nothing**, so it copies the diagonal. In 1143 the table counted matches, so a match added 1; here it counts operations, and the `+ 1` belongs to the mismatch.
- **The question asks for a number, so the table only holds numbers.** I first thought I'd have to perform the edits. The actual edits could be recovered afterwards by walking back from the bottom-right cell to whichever neighbour produced each value.
