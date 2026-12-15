student_count = int(input("Students: "))

if student_count <= 0:
    print("Enter at least one student.")
else:
    total = 0
    highest = 0

    for student in range(1, student_count + 1):
        score = int(input(f"Score {student}: "))
        total += score

        if student == 1 or score > highest:
            highest = score

    average = total / student_count
    print(f"Total: {total}  Avg: {average:.2f}")
    print(f"Highest: {highest}")
