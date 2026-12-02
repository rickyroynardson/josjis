def main():
    colors = "roygbv"
    curr = 0
    result = 0

    with open("input.txt") as f:
        input = f.read().strip()

    for c in input:
        # find c, by loop the colors
        # e.g: to find next r, we need to walk the colors until its 0 again (next r)
        while True:
            curr = (curr + 1) % len(colors)
            result += 1
            if c == colors[curr]:
                break

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
