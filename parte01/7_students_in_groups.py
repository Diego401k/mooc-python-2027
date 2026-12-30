student = int(input("How many students on the course? "))
group = int(input("Desired group size? "))
groups = (student + group - 1) // group

print(f"How many students on the course? {student}")
print(f"desired group size? {group}")
print(f"Number of groups formed: {groups}")
