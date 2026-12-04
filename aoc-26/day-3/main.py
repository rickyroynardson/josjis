from collections import defaultdict


def main():
    rows = defaultdict(set)
    with open("input.txt") as f:
        for r, line in enumerate(f):
            for c, char in enumerate(line):
                if char == "#":
                    rows[r].add(c)

    count = 0
    for r, cols in rows.items():
        cols = list(cols)
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                c1 = cols[i]
                c2 = cols[j]

                # set didn't guarantee order, so we use abs
                dist = abs(c2 - c1)
                if (
                    rows.get(r + dist)
                    and c1 in rows.get(r + dist)
                    and c2 in rows.get(r + dist)
                ):
                    count += 1

    print(f"result: {count}")


if __name__ == "__main__":
    main()
