def simulateAlgorithm(seed, minLength):
    n = 1
    seen = 0
    string = seed
    while seen < minLength:
        substring = string[:n]
        print(substring)
        string += substring[::-1]
        print(f"Full string: {string}")
        string = string[n:]
        print(f"stored string: {string}")
        n += 1
        seen += n
        print(string)
    return string

if __name__ == "__main__":
    algorithmString = simulateAlgorithm("abcde", 68)
    print(f"Part 1: {algorithmString[1390:1406]}")

    #algorithmString = simulateAlgorithm("gncqthjs", 100000000001407)
    print(f"Part 2: {algorithmString[ 100000000001390:100000000001406]}")