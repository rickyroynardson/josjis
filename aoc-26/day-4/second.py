def shortest_instruction(line: str) -> int:
    for l in range(1, len(line) + 1):
        e = [None] * len(line)
        valid = True

        for i, ch in enumerate(line):
            if ch == "?":
                continue

            slot = i % l

            if e[slot] is None:
                e[slot] = ch
            if e[slot] != ch:
                valid = False
                break

        if valid:
            return l

    return 0


def main():
    with open("input.txt") as f:
        input = "".join(line.strip() for line in f)

    print(f"result: {shortest_instruction(input)}")


if __name__ == "__main__":
    main()
