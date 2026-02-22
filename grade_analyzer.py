def process_scores(students):
    averages = {}
    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        averages[name] = round(avg, 2)
    return averages


def classify_grades(averages):
    classified = {}
    for name, avg in averages.items():
        if avg >= 90:
            grade = "A"
        elif avg >= 75:
            grade = "B"
        elif avg >= 60:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)
    return classified


def generate_report(classified, passing_avg=70):
    total_students = len(classified)
    passed = 0
    failed = 0

    print("===== Student Grade Report =====")

    for name, (avg, grade) in classified.items():
        if avg >= passing_avg:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        print(f"{name} | Avg: {avg} | Grade: {grade} | Status: {status}")

    print("=================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


if __name__ == "__main__":
    students = {
        "Alice": [85, 90, 84],
        "Bob": [60, 65, 63],
        "Clara": [95, 96, 98]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)