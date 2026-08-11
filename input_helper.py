"""
input_helper.py
================
Collects marks from the user for each subject.
"""

from config import SUBJECTS, MAX_MARK


def get_marks():
    """Prompts the user for a mark in each subject and returns a dict."""
    marks = {}
    print("Enter marks for the following 5 subjects (0-100):\n")

    for subject in SUBJECTS:
        while True:
            try:
                mark = float(input(f"  {subject}: "))
                if 0 <= mark <= MAX_MARK:
                    marks[subject] = mark
                    break
                else:
                    print(f"    Please enter a value between 0 and {MAX_MARK}.")
            except ValueError:
                print("    Invalid input. Please enter a number.")

    return marks
