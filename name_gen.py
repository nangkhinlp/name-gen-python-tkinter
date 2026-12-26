import random

first_names = []
last_names = []

file = "name_data_raw.txt"

with open(file, "r", encoding="utf-8") as f:
    for line in f:
        names = line.split()
        if names:
            first_names.append(names[0])
            last_names.append(names[-1])

def gen_name():
    return random.choice(first_names) + " " + random.choice(last_names)