#!/usr/bin/env python3
"""Demo script for student_analytics module."""

from student_analytics import (
    create_student,
    calculate_gpa,
    get_top_performers,
    generate_report,
    classify_students
)


def main():
    """Demonstrate the student analytics functionality."""
    print("Student Analytics Demo")
    print("=" * 50)
    
    print("\n1. Creating Students:")
    students = [
        create_student("Alice Johnson", "R001", math=95, science=92, english=88),
        create_student("Bob Smith", "R002", math=78, science=82, english=85),
        create_student("Charlie Brown", "R003", math=65, science=70, english=68),
        create_student("Diana Prince", "R004", math=88, science=91, english=94),
        create_student("Eva Green", "R005", math=92, science=89, english=90)
    ]
    
    for student in students:
        print(f"  Created: {student['name']} ({student['roll']})")
    
    print("\n2. GPA Calculations:")
    for student in students:
        marks = student["marks"].values()
        gpa = calculate_gpa(*marks)
        print(f"  {student['name']}: GPA = {gpa}")
    
    print("\n3. Top Performers:")
    top_math = get_top_performers(students, n=3, subject="math")
    print("  Top 3 in Math:")
    for i, student in enumerate(top_math, 1):
        print(f"    {i}. {student['name']}: {student['marks']['math']}")
    
    top_overall = get_top_performers(students, n=3)
    print("  Top 3 Overall:")
    for i, student in enumerate(top_overall, 1):
        avg = sum(student['marks'].values()) / len(student['marks'])
        print(f"    {i}. {student['name']}: {avg:.2f}")
    
    print("\n4. Student Reports:")
    alice_report = generate_report(
        students[0], 
        include_grade=True, 
        verbose=True
    )
    print("  Alice's Detailed Report:")
    for line in alice_report.split('\n'):
        print(f"    {line}")
    
    print("\n5. Student Classification:")
    classified = classify_students(students)
    for grade, grade_students in classified.items():
        print(f"  Grade {grade}: {len(grade_students)} student(s)")
        for student in grade_students:
            avg = sum(student['marks'].values()) / len(student['marks'])
            print(f"    - {student['name']}: {avg:.2f}")
    
    print("\n" + "=" * 50)
    print("Demo completed successfully!")


if __name__ == "__main__":
    main()
