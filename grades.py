"""
grades.py
=========
Calculation logic: totals, averages, and letter grades.
"""

from config import PASS_MARK


def calculate_total(marks):
    """Returns the sum of all marks."""
    return sum(marks.values())


def calculate_average(total, subject_count):
    """Returns the average mark."""
    return total / subject_count


def calculate_grade(average):
    """Determines the letter grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= PASS_MARK:
        return "D"
    else:
        return "F"

print("all the best")


def get_failed_subjects(marks):
    """Returns a list of subjects where the mark is below the pass mark."""
    return [subject for subject, mark in marks.items() if mark < PASS_MARK]
