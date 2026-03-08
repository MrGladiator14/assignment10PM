"""Test script for the improved text analyzer module."""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from text_analyzer_improved import analyze_text


def test_analyze_text():
    """Test various scenarios for the analyze_text function."""
    
    # Test case 1: Basic functionality with all options
    print("=== Test 1: All options enabled ===")
    text1 = "Hello world! This is a great day. I love programming."
    result1 = analyze_text(text1)
    print(f"Text: {text1}")
    print(f"Result: {result1}")
    print()
    
    # Test case 2: Selective analysis
    print("=== Test 2: Selective analysis ===")
    result2 = analyze_text(text1, count_words=True, sentiment_simple=False)
    print(f"Word count only: {result2}")
    print()
    
    # Test case 3: Empty text
    print("=== Test 3: Empty text ===")
    result3 = analyze_text("")
    print(f"Empty text result: {result3}")
    print()
    
    # Test case 4: Negative sentiment
    print("=== Test 4: Negative sentiment ===")
    text4 = "This is terrible and awful. I hate this horrible experience."
    result4 = analyze_text(text4, sentiment_simple=True)
    print(f"Negative text: {text4}")
    print(f"Sentiment result: {result4}")
    print()
    
    # Test case 5: No options specified (should use defaults)
    print("=== Test 5: Default options ===")
    result5 = analyze_text("Simple test sentence.")
    print(f"Default options: {result5}")
    print()
    
    # Test case 6: Type validation
    print("=== Test 6: Type validation ===")
    try:
        result6 = analyze_text(123)  # Should raise TypeError
        print("ERROR: Should have raised TypeError")
    except TypeError as e:
        print(f"Correctly raised TypeError: {e}")
    print()
    
    # Test case 7: Complex text
    print("=== Test 7: Complex text ===")
    text7 = "The quick brown fox jumps over the lazy dog! This sentence contains multiple words. Some are positive: excellent, brilliant, amazing. Others are negative: terrible, awful, horrible."
    result7 = analyze_text(text7)
    print(f"Complex text analysis: {result7}")


if __name__ == "__main__":
    test_analyze_text()
