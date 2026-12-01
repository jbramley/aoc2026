from collections import Counter
import math

def part2(input_file: str):
    with open(input_file) as f:
        c = Counter(int(s.strip()) for s in f.readlines())
    print(math.prod([x[0] for x in c.most_common()[-3:]]))

def part1(input_file: str):
    with open(input_file) as f:
        c = Counter(int(s.strip()) for s in f.readlines())
    print(math.prod([x[0] for x in c.most_common(3)]))

def main():
    part2()



if __name__ == '__main__':
    main()
