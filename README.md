# Student Analytics Module

A comprehensive Python module for student performance tracking and analytics.

## Features

- **Student Management**: Create and manage student records with marks
- **GPA Calculation**: Calculate GPA with customizable scales
- **Performance Ranking**: Rank students by subject or overall performance
- **Report Generation**: Generate detailed student reports with multiple options
- **Grade Classification**: Automatically classify students into grade categories

## Installation

No external dependencies required. Simply import the module:

```python
from student_analytics import (
    create_student,
    calculate_gpa,
    get_top_performers,
    generate_report,
    classify_students
)
```

## Functions

### `create_student(name: str, roll: str, **marks: int) -> dict`

Creates a student dictionary with personal information and marks.

**Parameters:**
- `name`: Student's full name
- `roll`: Student's roll number or ID
- `**marks`: Variable keyword arguments for subject marks (0-100)

**Returns:** Dictionary containing student information

**Example:**
```python
student = create_student("John Doe", "R001", math=85, science=90)
```

### `calculate_gpa(*marks: float, scale: float = 10.0) -> float`

Calculates average GPA from given marks.

**Parameters:**
- `*marks`: Variable number of marks or GPA values
- `scale`: Maximum scale for GPA calculation (default: 10.0)

**Returns:** Calculated GPA as float

**Example:**
```python
gpa = calculate_gpa(85, 90, 78)  # Returns 8.43
```

### `get_top_performers(students: list[dict], n: int = 5, subject: str = None) -> list[dict]`

Gets top performing students based on subject marks or overall average.

**Parameters:**
- `students`: List of student dictionaries
- `n`: Number of top performers to return (default: 5)
- `subject`: Specific subject to rank by, or None for overall average

**Returns:** List of top performing students sorted by performance

**Example:**
```python
top_math = get_top_performers(students, n=3, subject="math")
top_overall = get_top_performers(students, n=5)
```

### `generate_report(student: dict, **options: bool) -> str`

Generates a formatted report for a student.

**Parameters:**
- `student`: Student dictionary containing name, roll, and marks
- `**options`: Report formatting options:
  - `include_rank` (bool): Include rank information
  - `include_grade` (bool): Include grade information
  - `verbose` (bool): Include detailed information

**Returns:** Formatted string report

**Example:**
```python
report = generate_report(student, include_grade=True, verbose=True)
```

### `classify_students(students: list[dict]) -> dict`

Classifies students into grade categories using collections.defaultdict.

**Parameters:**
- `students`: List of student dictionaries

**Returns:** Dictionary with grade categories as keys and lists of students as values

**Grade Scale:**
- A: 90-100
- B: 80-89
- C: 70-79
- D: 60-69
- F: 0-59

**Example:**
```python
classified = classify_students(students)
print(classified['A'])  # Students with grade A
```

## Error Handling

All functions include comprehensive error handling:

- **Type checking**: Validates input types
- **Range validation**: Ensures marks are within 0-100
- **Required fields**: Validates required dictionary keys
- **Empty data**: Handles empty lists and missing data gracefully

## Testing

Run the comprehensive test suite:

```bash
python run_tests.py
```

The test suite includes:
- 44 individual test cases
- Edge case testing
- Integration testing
- Error condition validation

## Demo

Run the demo to see all functionality in action:

```bash
python demo.py
```

## Code Standards

- **PEP 8 compliant**: Follows Python style guidelines
- **Type hints**: All functions include complete type annotations
- **Google-style docstrings**: Comprehensive documentation for all functions
- **Robust edge case handling**: Handles empty lists, missing keys, invalid types

## File Structure

```
assignment10PM/
├── student_analytics.py    # Main module
├── test_analytics.py      # Test suite
├── run_tests.py          # Test runner
├── demo.py               # Demo script
└── README.md            # This file
```

## Examples

### Basic Usage

```python
# Create students
students = [
    create_student("Alice", "R001", math=95, science=92),
    create_student("Bob", "R002", math=78, science=82)
]

# Calculate GPA
alice_gpa = calculate_gpa(*students[0]["marks"].values())

# Get top performers
top_students = get_top_performers(students, n=3)

# Generate report
report = generate_report(students[0], include_grade=True, verbose=True)

# Classify by grade
classified = classify_students(students)
```
