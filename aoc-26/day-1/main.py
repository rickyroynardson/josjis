import heapq


def main():
    freq = {}
    with open("input.txt") as f:
        for line in f:
            num = int(line)
            freq[num] = freq.get(num, 0) + 1

    result = 1

    # first approach: sorting
    # for k, _ in sorted(freq.items(), key=lambda item: item[1], reverse=True)[:3]:
    #     result *= k

    # min-heap approach
    # keep up to 3 items and discard the smallest on each step
    heap = []
    for n, c in freq.items():
        if len(heap) < 3:
            heapq.heappush(heap, (c, n))
        else:
            heapq.heappushpop(heap, (c, n))

    for _, n in heap:
        result *= n

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
