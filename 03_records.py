records=[("R25EV030","Nisha",95),("R25EV048","Shayan",90),("R25EV050","Shreyas",100)]
with open("students.csv","w") as f:
    for srn,name,marks in records:
        f.write(f"{srn},{name},{marks}\n")
with open("students.csv") as f:
    for line in f:
        srn,name,marks=line.strip().split(",")
        print(f"{name:<8} {srn} {int(marks):>3}")
with open("students.csv", "w") as f:
    f.write("R25EV030,Nisha,95\nR25EV048,Shayan,90\nR25EV050,Shreyas,100\n")
with open("students.csv") as f:
    lines=f.readlines()
with open("students.csv", "w") as f:
    for line in lines:
        if line.startswith("R25EV030"):
            line="R25EV030,Nisha,95\n"
        f.write(line)
print(open("students.csv").read(),end="")