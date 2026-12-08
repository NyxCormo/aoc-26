from pathlib import Path
from itertools import product
from tqdm import tqdm
import re

RES = Path(__file__).parent.parent / "resources" / "day08"
ex = (RES / "example.txt").read_text()
data = (RES / "input.txt").read_text()

input = data

def augment(seed, i):
    return seed + seed[i-1:i+i-1][::-1]

def solve1():
    for line in input.splitlines():
        if re.fullmatch(r"Seed: [a-z]+", line):
            seed = line.split(" ")[1]
            print(seed)
            
        if re.fullmatch(r"Password start: [0-9]+", line):
            password_start = int(line.split(" ")[2])
            print(password_start)

        if re.fullmatch(r"Password length: [0-9]+", line):
            password_length = int(line.split(" ")[2])
            print(password_length)

    length = password_start + password_length

    i = 1
    while len(seed) < length:
        seed = augment(seed, i)
        print(f"Augmented seed: {seed}")
        i += 1
        
    result = seed[password_start-1:password_start + password_length-1]
    print(f"Result: {result}")
    
    

def pos_letter(seed, position):
    while position > len(seed):
        N = 1
        prev_len = len(seed)
        while prev_len + N < position:
            prev_len += N
            N += 1

        k = position - prev_len

        position = 2 * N - k
    return seed[position - 1]

def solve2():
    for line in input.splitlines():
        if re.fullmatch(r"Seed: [a-z]+", line):
            seed = line.split(" ")[1]
            print(seed)
            
        if re.fullmatch(r"Password start: [0-9]+", line):
            password_start = int(line.split(" ")[2]) +  100000000000000
            print(password_start)

        if re.fullmatch(r"Password length: [0-9]+", line):
            password_length = int(line.split(" ")[2])
            print(password_length)

    length = password_start + password_length

    i = 1
    seed_len = len(seed)
    while seed_len < length:
        seed_len = seed_len + i
        i += 1
        
    """
    Pour chaque lettre du mdp final :
    On calcule la position de la lettre précédente (on connait le numéro d'itération 
    et on peut donc calculer la position de la lettre précédente, puis on boucle pour
    les positions précédentes jusqu'à arriver à une position dans le seed initial.)
    La lettre finale est donc la lettre du seed initiale à cette position.
    Ex : 
        abcde
        après 3 itérations :
        abcdeacbedc
        si on cherche la 7e lettre, on sait que c'est la 3e lettre de la 2e itération, 
        donc la 3e lettre de la 1ère itération, donc la 3e lettre du seed initial.
    
    idée : 
        pour la formule position : idées
        si x = (k position dans N itération)
        on prend le segement [N:2N]
        on prend la position 2N-k pour le nouveau k, on reprend un nouveau N
        on répète jusqu'à ce que k soit dans le segment initial
    """
    results = []
    for i in tqdm(range(password_length)):
        results.append(pos_letter(seed, password_start + i))

    print(f"Result: {''.join(results)}")



solve2()