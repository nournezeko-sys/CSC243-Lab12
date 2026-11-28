scores = []

try:
    with open("scores.txt", "r") as file:

        for line in file:
            parts = line.strip().split(",")

            name = parts[0]

            try:
                score = int(parts[1])
                scores.append([name, score])

            except ValueError:
                continue

except FileNotFoundError:
    print("File not found.")


for student in scores:
    if student[0] == "Karim":
        print(student[1])

print(len(scores))


new_scores = []

for student in scores:

    name = student[0]
    score = student[1]

    if name == "Maya":
        score = 88

    if name != "Nour":
        new_scores.append([name, score])


with open("scores.txt", "w") as file:

    for student in new_scores:
        file.write(student[0] + "," + str(student[1]) + "\n")


with open("pass.txt", "w") as file:

    for student in new_scores:

        if student[1] >= 60:
            file.write(student[0] + "\n")
