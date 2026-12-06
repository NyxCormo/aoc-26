from pathlib import Path
from itertools import product
from tqdm import tqdm

RES = Path(__file__).parent.parent / "resources" / "day04"
ex = (RES / "example.txt").read_text()
data = (RES / "input.txt").read_text()

input = data



def bruteforce(line):
    
    pos = []
    for i in range(len(line)):
        if line[i] == "?":
            pos.append(i)    
            
    letters = set(line) - {"?"} or {"r"}

    best = len(line)
    for combo in product(letters, repeat=len(pos)):
        l = list(line)
        for i, c, in zip(pos, combo):
            l[i] = c
        best = min(best, count_repeat(l))
        
    return best
    
def count_repeat(line):
    for rep in range(1, len(line) + 1):
        if all(line[i] == line[i % rep] for i in range(len(line))):
            return rep

def solve1():
    answer = 0
    for line in tqdm(input.splitlines()):
        line = list(line)
        answer += bruteforce(line)
    print(answer)
    
def inverted_bruteforce(line):
    for ite in range(1, len(line) + 1):
        if motif_possible(line, ite):
            return ite

def motif_possible(line, ite):
    for k in range(ite):
        lettres = set(line[k::ite]) - {"?"}
        if len(lettres) > 1:
            return False
    return True

def solve2():
    barcode = ""
    for line in input.splitlines():
        barcode += line
    print(inverted_bruteforce(barcode))
    
solve1()
solve2()