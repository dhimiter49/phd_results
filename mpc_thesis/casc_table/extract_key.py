import sys
import csv

key_name = sys.argv[1]
list_of_files = sys.argv[2:]

for file_name in list_of_files:
    with open(file_name, 'r') as f:
        reader = csv.DictReader(f)  # Reads rows as OrderedDicts
        column_values = [row[key_name] for row in reader]
    
    print(file_name)
    print(column_values)
