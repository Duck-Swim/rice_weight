import csv

with open('mark.txt', 'r') as f_in, open('rice_labels.csv', 'w', newline='') as f_out:
    writer = csv.writer(f_out)
    writer.writerow(['filename', 'weight','split'])  # 写表头
    for line in f_in:
        parts = line.split()
        if len(parts) == 2:
            parts.append('train')
            writer.writerow(parts)
        elif len(parts) == 3:
            parts.pop(2)
            parts.append('test')
            writer.writerow(parts)