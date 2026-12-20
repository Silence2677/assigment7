n = int(input().strip())
records = {}

for _ in range(n):
    parts = input().split()
    student_id = parts[0]
    name = parts[1]
    major = parts[2]
    gpa = float(parts[3])
    records[student_id] = [name, major, gpa]

for student_id, values in records.items():
    print(f"{student_id}: {values}")