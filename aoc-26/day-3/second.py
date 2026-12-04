from itertools import combinations


def main():
    trees = set()
    with open("input.txt") as f:
        for r, rows in enumerate(f):
            for c, char in enumerate(rows):
                if char == "#":
                    trees.add((r, c))

    count = 0

    for t1, t2 in combinations(trees, 2):
        dist_row = t2[0] - t1[0]
        dist_col = t2[1] - t1[1]

        for vr, vc in [(dist_col, -dist_row), (-dist_col, dist_row)]:
            t3 = (t1[0] + vr, t1[1] + vc)
            t4 = (t2[0] + vr, t2[1] + vc)
            if t3 in trees and t4 in trees:
                count += 1

    # // 4, 1 square have 4 side that point to same square
    print(f"result: {count // 4}")


if __name__ == "__main__":
    main()
