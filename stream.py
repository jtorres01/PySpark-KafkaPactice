csv_file = "Dataset50.csv"

with open(csv_file, 'r') as file:
    lines = file.readlines()
    while lines: 
        streamed_lines += lines
        line = file.readline()