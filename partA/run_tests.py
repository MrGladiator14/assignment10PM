#!/usr/bin/env python3
"""Simple test runner for student_analytics tests."""

import sys
import traceback
from test_analytics import (
    TestCreateStudent,
    TestCalculateGPA,
    TestGetTopPerformers,
    TestGenerateReport,
    TestClassifyStudents
)


def run_test_class(test_class):
    """Run all tests in a test class."""
    print(f"\n=== Running {test_class.__name__} ===")
    
    test_instance = test_class()
    test_methods = [method for method in dir(test_instance) 
                   if method.startswith('test_')]
    
    passed = 0
    failed = 0
    
    for method_name in test_methods:
        try:
            print(f"  Running {method_name}...", end=" ")
            method = getattr(test_instance, method_name)
            method()
            print("PASSED")
            passed += 1
        except Exception as e:
            print(f"FAILED: {e}")
            if "--verbose" in sys.argv:
                traceback.print_exc()
            failed += 1
    
    return passed, failed


def run_integration_tests():
    """Run integration tests."""
    print("\n=== Running Integration Tests ===")
    
    try:
        from test_analytics import test_integration_workflow
        print("  Running test_integration_workflow...", end=" ")
        test_integration_workflow()
        print("PASSED")
        return 1, 0
    except Exception as e:
        print(f"FAILED: {e}")
        if "--verbose" in sys.argv:
            traceback.print_exc()
        return 0, 1


def main():
    """Main test runner."""
    print("Student Analytics Test Suite")
    print("=" * 40)
    
    total_passed = 0
    total_failed = 0
    
    # Run unit tests
    test_classes = [
        TestCreateStudent,
        TestCalculateGPA,
        TestGetTopPerformers,
        TestGenerateReport,
        TestClassifyStudents
    ]
    
    for test_class in test_classes:
        passed, failed = run_test_class(test_class)
        total_passed += passed
        total_failed += failed
    
    # Run integration tests
    passed, failed = run_integration_tests()
    total_passed += passed
    total_failed += failed
    
    # Summary
    print("\n" + "=" * 40)
    print(f"SUMMARY: {total_passed} passed, {total_failed} failed")
    
    if total_failed == 0:
        print("All tests PASSED! ✓")
        return 0
    else:
        print("Some tests FAILED! ✗")
        return 1


if __name__ == "__main__":
    sys.exit(main())
