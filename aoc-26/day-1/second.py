import heapq


def main():
    freq = {}
    with open("input.txt") as f:
        for line in f:
            num = int(line)
            freq[num] = freq.get(num, 0) + 1

    result = 1

    # max-heap
    heap = []
    for n, c in freq.items():
        if len(heap) < 3:
            heapq.heappush_max(heap, (c, n))
        else:
            heapq.heappushpop_max(heap, (c, n))

    for _, n in heap:
        result *= n

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
