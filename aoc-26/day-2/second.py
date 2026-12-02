def main():
    colors = "roygbv"
    freq = {}

    with open("input.txt") as f:
        input = f.read().strip()
    for c in input:
        freq[c] = freq.get(c, 0) + 1

    curr = 0
    result = 0

    for _ in range(len(input)):
        for i in range(len(colors)):
            # target from the latest, -1 % 6 = 5
            target = (curr - i) % len(colors)
            color = colors[target]

            if freq.get(color, 0) > 0:
                result += len(colors) - i
                freq[color] -= 1
                curr = target
                break

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
