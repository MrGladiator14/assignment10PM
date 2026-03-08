"""Student Analytics Module.

This module provides functions for tracking and analyzing student performance,
including GPA calculation, ranking, report generation, and classification.
"""

from collections import defaultdict
from typing import Dict, List, Optional, Union


def create_student(name: str, roll: str, **marks: int) -> Dict[str, Union[str, Dict[str, int]]]:
    """Create a student dictionary with personal information and marks.
    
    Args:
        name: The student's full name.
        roll: The student's roll number or ID.
        **marks: Variable keyword arguments for subject marks.
        
    Returns:
        A dictionary containing student information and marks.
        
    Raises:
        ValueError: If name or roll is empty, or if any mark is not between 0-100.
        TypeError: If name or roll is not a string.
        
    Example:
        >>> student = create_student("John Doe", "R001", math=85, science=90)
        >>> print(student['name'])
        John Doe
    """
    if not isinstance(name, str):
        raise TypeError("Name must be a string")
    if not isinstance(roll, str):
        raise TypeError("Roll must be a string")
    
    if not name.strip():
        raise ValueError("Name cannot be empty")
    if not roll.strip():
        raise ValueError("Roll cannot be empty")
    
    for subject, mark in marks.items():
        if not isinstance(mark, (int, float)):
            raise TypeError(f"Mark for {subject} must be a number")
        if mark < 0 or mark > 100:
            raise ValueError(f"Mark for {subject} must be between 0 and 100")
    
    return {
        "name": name.strip(),
        "roll": roll.strip(),
        "marks": dict(marks)
    }


def calculate_gpa(*marks: float, scale: float = 10.0) -> float:
    """Calculate average GPA from given marks.
    
    Args:
        *marks: Variable number of marks or GPA values.
        scale: The maximum scale for GPA calculation (default: 10.0).
        
    Returns:
        The calculated GPA as a float.
        
    Raises:
        ValueError: If no marks are provided or scale is not positive.
        TypeError: If marks or scale are not numbers.
        
    Example:
        >>> gpa = calculate_gpa(8.5, 9.0, 7.5)
        >>> print(f"GPA: {gpa:.2f}")
        GPA: 8.33
    """
    if not marks:
        raise ValueError("At least one mark must be provided")
    
    if not isinstance(scale, (int, float)):
        raise TypeError("Scale must be a number")
    
    if scale <= 0:
        raise ValueError("Scale must be positive")
    
    for mark in marks:
        if not isinstance(mark, (int, float)):
            raise TypeError("All marks must be numbers")
    
    average = sum(marks) / len(marks)
    return round((average / 100) * scale, 2) if max(marks) > 10 else round(average, 2)


def get_top_performers(
    students: List[Dict[str, Union[str, Dict[str, int]]]], 
    n: int = 5, 
    subject: Optional[str] = None
) -> List[Dict[str, Union[str, Dict[str, int]]]]:
    """Get top performing students based on subject marks or overall average.
    
    Args:
        students: List of student dictionaries.
        n: Number of top performers to return (default: 5).
        subject: Specific subject to rank by, or None for overall average.
        
    Returns:
        List of top performing students sorted by performance.
        
    Raises:
        ValueError: If students list is empty or n is not positive.
        TypeError: If students is not a list or n is not an integer.
        KeyError: If subject is specified but not found in student marks.
        
    Example:
        >>> top = get_top_performers(students, n=3, subject="math")
        >>> for student in top:
        ...     print(student['name'])
    """
    if not isinstance(students, list):
        raise TypeError("Students must be a list")
    
    if not students:
        raise ValueError("Students list cannot be empty")
    
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    
    if n <= 0:
        raise ValueError("n must be positive")
    
    if subject is not None and not isinstance(subject, str):
        raise TypeError("Subject must be a string")
    
    def get_student_score(student: Dict[str, Union[str, Dict[str, int]]]) -> float:
        """Helper function to get student score for ranking."""
        marks = student.get("marks", {})
        
        if subject:
            if subject not in marks:
                raise KeyError(f"Subject '{subject}' not found in student marks")
            return marks[subject]
        else:
            if not marks:
                return 0.0
            return sum(marks.values()) / len(marks)
    
    # Sort students by score (descending)
    sorted_students = sorted(students, key=get_student_score, reverse=True)
    
    # Return top n students
    return sorted_students[:n]


def generate_report(student: Dict[str, Union[str, Dict[str, int]]], **options: bool) -> str:
    """Generate a formatted report for a student.
    
    Args:
        student: Student dictionary containing name, roll, and marks.
        **options: Report formatting options:
            - include_rank (bool): Include rank information.
            - include_grade (bool): Include grade information.
            - verbose (bool): Include detailed information.
            
    Returns:
        Formatted string report.
        
    Raises:
        ValueError: If student dictionary is missing required keys.
        TypeError: If student is not a dictionary.
        
    Example:
        >>> report = generate_report(student, include_grade=True, verbose=True)
        >>> print(report)
    """
    if not isinstance(student, dict):
        raise TypeError("Student must be a dictionary")
    
    required_keys = ["name", "roll", "marks"]
    for key in required_keys:
        if key not in student:
            raise ValueError(f"Student dictionary missing required key: {key}")
    
    name = student["name"]
    roll = student["roll"]
    marks = student["marks"]
    
    # Extract options with defaults
    include_rank = options.get("include_rank", False)
    include_grade = options.get("include_grade", False)
    verbose = options.get("verbose", False)
    
    # Build report
    report_lines = [f"Student Report: {name} ({roll})"]
    
    if marks:
        if verbose:
            report_lines.append("Subject-wise Marks:")
            for subject, mark in marks.items():
                report_lines.append(f"  {subject}: {mark}")
        
        average = sum(marks.values()) / len(marks)
        report_lines.append(f"Average: {average:.2f}")
        
        if include_grade:
            grade = _get_grade(average)
            report_lines.append(f"Grade: {grade}")
        
        if include_rank:
            report_lines.append("Rank: To be calculated with peer comparison")
    else:
        report_lines.append("No marks available")
    
    return "\n".join(report_lines)


def classify_students(students: List[Dict[str, Union[str, Dict[str, int]]]]) -> Dict[str, List[Dict[str, Union[str, Dict[str, int]]]]]:
    """Classify students into grade categories.
    
    Args:
        students: List of student dictionaries.
        
    Returns:
        Dictionary with grade categories as keys and lists of students as values.
        
    Raises:
        ValueError: If students list is empty.
        TypeError: If students is not a list.
        
    Example:
        >>> classified = classify_students(students)
        >>> print(classified['A'])  # Students with grade A
    """
    if not isinstance(students, list):
        raise TypeError("Students must be a list")
    
    if not students:
        raise ValueError("Students list cannot be empty")
    
    classified = defaultdict(list)
    
    for student in students:
        if not isinstance(student, dict):
            continue
            
        marks = student.get("marks", {})
        if marks:
            average = sum(marks.values()) / len(marks)
            grade = _get_grade(average)
            classified[grade].append(student)
        else:
            classified["No Grade"].append(student)
    
    return dict(classified)


def _get_grade(average: float) -> str:
    """Helper function to determine grade based on average marks.
    
    Args:
        average: The average marks.
        
    Returns:
        Grade as a string (A, B, C, D, F).
    """
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
