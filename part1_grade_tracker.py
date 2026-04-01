# grade tracker assignment - part 1
# my roll: [YOUR ROLL NUMBER]

# --- task 1 ---

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

all_students = []

for entry in raw_students:
    fixed_name = entry["name"].strip().title()
    roll_num = int(entry["roll"])
    # split on ", " and convert each to int
    mark_vals = [int(x) for x in entry["marks_str"].split(", ")]

    # name check - every word should be letters only
    name_ok = True
    for part in fixed_name.split():
        if not part.isalpha():
            name_ok = False

    validity = "✓ Valid name" if name_ok else "✗ Invalid name"
    print(fixed_name, "->", validity)

    print("================================")
    print(f"Student : {fixed_name}")
    print(f"Roll No : {roll_num}")
    print(f"Marks   : {mark_vals}")
    print("================================")
    print()

    all_students.append({"name": fixed_name, "roll": roll_num, "marks": mark_vals})

# roll 103 caps and lower
for st in all_students:
    if st["roll"] == 103:
        print(st["name"].upper())
        print(st["name"].lower())


# --- task 2 ---

sname = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print(f"\nSubject-wise report for {sname}\n")

for i, sub in enumerate(subjects):
    m = marks[i]
    if m >= 90:
        grade = "A+"
    elif m >= 80:
        grade = "A"
    elif m >= 70:
        grade = "B"
    elif m >= 60:
        grade = "C"
    else:
        grade = "F"
    print(sub, ":", m, "->", grade)

total = sum(marks)
avg = round(total / len(marks), 2)
print("\nTotal marks:", total)
print("Average:", avg)

# find highest and lowest manually since we need subject name too
best_i = 0
worst_i = 0
for i in range(1, len(marks)):
    if marks[i] > marks[best_i]:
        best_i = i
    if marks[i] < marks[worst_i]:
        worst_i = i

print(f"Best subject: {subjects[best_i]} ({marks[best_i]})")
print(f"Worst subject: {subjects[worst_i]} ({marks[worst_i]})")

# add new subjects via while loop
print("\nEnter new subjects. Type 'done' to stop.\n")
count_added = 0

while True:
    subj = input("subject name: ")
    if subj.strip().lower() == "done":
        break
    raw_mark = input("marks (0-100): ")
    try:
        entered = int(raw_mark)
        if 0 <= entered <= 100:
            subjects.append(subj)
            marks.append(entered)
            count_added += 1
        else:
            print("out of range, skipped")
    except ValueError:
        print("not a valid number, skipped")

print(f"\nadded {count_added} subject(s)")
new_avg = round(sum(marks) / len(marks), 2)
print("new average:", new_avg)


# --- task 3 ---

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

passed = 0
failed = 0
topper = ("", 0)
all_avgs = []

for nm, ml in class_data:
    a = round(sum(ml) / len(ml), 2)
    all_avgs.append(a)
    status = "Pass" if a >= 60 else "Fail"
    if status == "Pass":
        passed += 1
    else:
        failed += 1
    if a > topper[1]:
        topper = (nm, a)
    print(f"{nm:<17} | {a:^7} | {status}")

print(f"\npassed: {passed}, failed: {failed}")
print(f"topper: {topper[0]} with {topper[1]}")
print(f"class avg: {round(sum(all_avgs) / len(all_avgs), 2)}")


# --- task 4 ---

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()
print("\nstripped:\n", clean_essay)

print("\ntitle case:\n", clean_essay.title())

py_count = clean_essay.count("python")
print(f"\n'python' found {py_count} times")

print("\nafter replace:\n", clean_essay.replace("python", "Python 🐍"))

sentence_list = clean_essay.split(". ")
print("\nsentences list:", sentence_list)

print("\nnumbered:")
for idx, sent in enumerate(sentence_list):
    if not sent.endswith("."):
        sent += "."
    print(f"{idx+1}. {sent}")
