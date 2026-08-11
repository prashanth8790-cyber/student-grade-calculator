"""
main.py
=======
Entry point of the program. Run with:
    python main.py
"""

from input_helper import get_marks
from grades import calculate_total, calculate_average, calculate_grade, get_failed_subjects
from utils import display_report


def main():
    marks = get_marks()

    total = calculate_total(marks)
    average = calculate_average(total, len(marks))
    grade = calculate_grade(average)
    failed_subjects = get_failed_subjects(marks)

    display_report(marks, total, average, grade, failed_subjects)


if __name__ == "__main__":
    main()
