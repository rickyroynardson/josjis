def shortest_instruction(line: str) -> int:
    # o??v???y
    line = line.strip()
    if not line:
        return 0

    # 1 to 8, at worst, 8 instruction needed
    for l in range(1, len(line) + 1):
        # [o, None, y, v, None, None, None, None]
        expected = [None] * len(line)
        valid = True

        for i, ch in enumerate(line):
            if ch == "?":
                continue

            slot = i % l
            if expected[slot] is None:
                expected[slot] = ch
            if expected[slot] != ch:
                valid = False
                break

        # 5, valid
        if valid:
            return l
    return 0


def main():
    result = 0

    with open("input.txt") as f:
        lines = f.readlines()

    for line in lines:
        result += shortest_instruction(line)

    print(f"result: {result}")


if __name__ == "__main__":
    main()
