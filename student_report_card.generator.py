
students = [
    {
        "name": "Alice",
        "scores": {"Math": 88, "English": 76, "Science": 91, "History": 65}
    },
    {
        "name": "Bob",
        "scores": {"Math": 45, "English": 52, "Science": 40, "History": 48}
    },
    {
        "name": "Chloe",
        "scores": {"Math": 95, "English": 92, "Science": 96, "History": 90}
    },
    {
        "name": "David",
        "scores": {"Math": 62, "English": 58, "Science": 70, "History": 64}
    }
]


def get_grade(avg):
    """Returns a letter grade and short remark based on the average score."""
    if avg >= 90:
        return "A (Excellent!)"
    elif avg >= 80:
        return "B (Good job!)"
    elif avg >= 70:
        return "C (Fair effort)"
    elif avg >= 50:
        return "D (Needs improvement)"
    else:
        return "F (Failed)"


def print_report(student):
    """Calculates metrics and prints a formatted report card for one student."""
    name = student["name"]
    scores = student["scores"]

    # Calculations
    avg = sum(scores.values()) / len(scores)
    grade = get_grade(avg)
    best_subject = max(scores, key=scores.get)
    weakest_subject = min(scores, key=scores.get)
    status = "PASSED" if avg >= 50 else "FAILED"

    # Formatting output
    print("=" * 41)
    print(f"REPORT CARD: {name}")
    print("=" * 41)

    for subject, score in scores.items():
        print(f"{subject:<10} : {score}")

    print("-" * 41)
    print(f"Average    : {avg:.1f} --> {grade}")
    print(f"Best       : {best_subject} ({scores[best_subject]})")
    print(f"Weakest    : {weakest_subject} ({scores[weakest_subject]})")
    print(f"Status     : {status}")
    print("=" * 41)
    print()  # Blank line between report cards

    return avg


def print_class_summary(student_list):
    """Loops through all students to calculate and print overall class statistics."""
    total_students = len(student_list)
    passed_count = 0
    failed_count = 0
    top_student = ""
    highest_avg = -1.0

    for student in student_list:
        scores = student["scores"]
        avg = sum(scores.values()) / len(scores)

        # Track pass/fail counts
        if avg >= 50:
            passed_count += 1
        else:
            failed_count += 1

        # Track highest average
        if avg > highest_avg:
            highest_avg = avg
            top_student = student["name"]

    print("--- Class Summary ---")
    print(f"Total students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {failed_count}")
    print(f"Top student    : {top_student} (average: {highest_avg:.1f})")


# Main program execution
if __name__ == "__main__":
    for student in students:
        print_report(student)

    print_class_summary(students)
