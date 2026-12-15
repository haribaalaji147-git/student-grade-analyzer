"""Student Grade Analyzer
Week 1 project: analyze student marks, assign grades, and print reports.
"""

PASS_MARK = 40          # minimum marks needed in EVERY subject to pass
MAX_MARKS = 100


def get_valid_mark(prompt):
    """Keep asking until the user enters a number from 0 to MAX_MARKS."""
    while True:
        try:
            mark = float(input(prompt))
            if 0 <= mark <= MAX_MARKS:
                return mark
            print(f"  Marks must be between 0 and {MAX_MARKS}.")
        except ValueError:
            print("  Please enter a valid number.")


def calculate_total_and_average(marks):
    """marks is a dict like {'Maths': 80, 'Physics': 72}."""
    total = sum(marks.values())
    average = total / len(marks)
    return total, average


def assign_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= PASS_MARK:
        return "E"
    return "F"


def get_status(marks):
    """Pass only if every subject is at or above PASS_MARK."""
    for subject, mark in marks.items():
        if mark < PASS_MARK:
            return "FAIL"
    return "PASS"


def analyze_student(name, marks):
    total, average = calculate_total_and_average(marks)
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": assign_grade(average),
        "status": get_status(marks),
    }


def print_report(student):
    print("\n" + "=" * 40)
    print(f"Student : {student['name']}")
    print("-" * 40)
    for subject, mark in student["marks"].items():
        print(f"{subject:<15}{mark:>8.1f}")
    print("-" * 40)
    print(f"{'Total':<15}{student['total']:>8.1f}")
    print(f"{'Average':<15}{student['average']:>8.2f}")
    print(f"{'Grade':<15}{student['grade']:>8}")
    print(f"{'Status':<15}{student['status']:>8}")
    print("=" * 40)


def print_class_summary(results):
    print("\n########## CLASS SUMMARY ##########")
    topper = max(results, key=lambda s: s["average"])
    passed = [s for s in results if s["status"] == "PASS"]
    class_avg = sum(s["average"] for s in results) / len(results)

    print(f"Students       : {len(results)}")
    print(f"Passed / Failed: {len(passed)} / {len(results) - len(passed)}")
    print(f"Class average  : {class_avg:.2f}")
    print(f"Topper         : {topper['name']} ({topper['average']:.2f}, grade {topper['grade']})")

    print("\nRanking:")
    ranked = sorted(results, key=lambda s: s["average"], reverse=True)
    for rank, s in enumerate(ranked, start=1):
        print(f"  {rank}. {s['name']:<15}{s['average']:>7.2f}  {s['grade']:<3}{s['status']}")


def main():
    print("=== Student Grade Analyzer ===")
    subjects = [x.strip() for x in input("Enter subjects (comma separated): ").split(",") if x.strip()]
    count = int(input("Number of students: "))

    results = []
    for i in range(1, count + 1):
        name = input(f"\nStudent {i} name: ").strip() or f"Student {i}"
        marks = {subject: get_valid_mark(f"  {subject}: ") for subject in subjects}
        results.append(analyze_student(name, marks))

    for student in results:
        print_report(student)

    print_class_summary(results)


if __name__ == "__main__":
    main()
