import sys
import csv

key_name = sys.argv[1]
list_of_files = sys.argv[2:]
M = [2, 5, 10, 20]
N = [11, 15, 18, 20]
tab = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
]

for file_name in list_of_files:
    if "nops" in file_name:
        continue
    with open(file_name, 'r') as f:
        reader = csv.DictReader(f)  # Reads rows as OrderedDicts
        column_values = [row[key_name] for row in reader]
    n = int(file_name.split("_")[2])
    m = int(file_name.split("_")[3])
    fst_idx = M.index(m)
    snd_idx = N.index(n)
    tab[fst_idx][snd_idx] = round(float(column_values[0]), 2)

    
    # print(file_name)
    # print(column_values)
print(tab)
