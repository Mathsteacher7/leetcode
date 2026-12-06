def countBits(n: int) -> list[int]:
    result = [0] * (n + 1)
    for i in range(n + 1):
        result[i] = result[i // 2] + i % 2
    return result
