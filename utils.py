"""
utils.py
========
Formats and displays the final grade report.
"""


def display_report(marks, total, average, grade, failed_subjects):
    """Prints a formatted grade report to the console."""
    print("\n" + "=" * 40)
    print("           STUDENT GRADE REPORT")
    print("=" * 40)

    for subject, mark in marks.items():
        print(f"  {subject:<20}: {mark:>6.2f}")

    print("-" * 40)
    print(f"  {'Total Marks':<20}: {total:>6.2f} / {len(marks) * 100}")
    print(f"  {'Average':<20}: {average:>6.2f}%")
    print(f"  {'Grade':<20}: {grade:>6}")
    print("-" * 40)

    if failed_subjects:
        print(f"  Failed subject(s): {', '.join(failed_subjects)}")
    else:
        print("  Passed all subjects!")

    print("=" * 40)
