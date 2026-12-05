from pathlib import Path

RES = Path(__file__).parent.parent / "resources" / "day01"
ex = (RES / "example.txt").read_text()
data = (RES / "input.txt").read_text()

# Answer = 3 most common IDs multpiplied together

count = {}
for line in data.splitlines():
    count[line] = count.get(line, 0) + 1
    
top_counts = sorted(count, key=count.get, reverse=True)
id_1, id_2, id_3 = top_counts[:3]
id_4, id_5, id_6 = top_counts[-3:]
answer = int(id_1) * int(id_2) * int(id_3)
answer2 = int(id_4) * int(id_5) * int(id_6)

print(answer)
print(answer2)
