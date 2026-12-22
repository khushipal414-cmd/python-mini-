name = input("Name :").strip()
college = input("College :").strip()
semester = input("Semester :").strip()
branch = input("Branch:").strip()

line = "+"+"-" * 40 + "+"
print(line)
print(f"|{'Name': <10} :{name: <27}|")
print(f"|{'College': <10} :{college: <27}|")
print(f"|{'Semester': <10} :{semester: <27}|")
print(f"|{'Branch': <10} :{branch: <27}|")
print(line)