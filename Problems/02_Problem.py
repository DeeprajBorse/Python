def min_adjacent_swaps(s:str) -> int:
    def count_swap(target: str) -> int:
        pos = [i for i, ch in enumerate(s) if ch == target]
        k = len(pos)
        if k <= 1:
            return 0

        mid = k//2
        swaps = 0
        for i in range(k):
            target_pos = pos[mid] - mid + 1
            swaps += abs(pos[i] - target_pos)
        return swaps

    return min(count_swap('1'), count_swap('0'))   

print(min_adjacent_swaps("101010")) 