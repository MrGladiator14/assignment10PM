"""Text analysis module with comprehensive text processing capabilities.

This module provides text analysis functions that follow the Single Responsibility
Principle, with each function handling one specific type of analysis.
"""

import re
from typing import Any, Dict, List, TypedDict


class WordCountResult(TypedDict):
    """Result type for word count analysis."""
    count: int


class SentenceCountResult(TypedDict):
    """Result type for sentence count analysis."""
    count: int


class LongestWordResult(TypedDict):
    """Result type for longest word analysis."""
    word: str
    length: int


class SentimentResult(TypedDict):
    """Result type for sentiment analysis."""
    sentiment: str
    positive_words: int
    negative_words: int
    total_words_analyzed: int


class AnalysisOptions(TypedDict, total=False):
    """Type for analysis options."""
    count_words: bool
    count_sentences: bool
    find_longest_word: bool
    sentiment_simple: bool


def _validate_text(text: str) -> str:
    """Validate and normalize input text.
    
    Args:
        text: Input text to validate.
        
    Returns:
        Validated text string.
        
    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(f"Expected str for text, got {type(text).__name__}")
    return text


def _extract_words(text: str) -> List[str]:
    """Extract words from text using regex pattern.
    
    Args:
        text: Input text.
        
    Returns:
        List of words found in the text.
    """
    return re.findall(r'\b\w+\b', text.lower())


def _extract_sentences(text: str) -> List[str]:
    """Extract sentences from text using punctuation detection.
    
    Args:
        text: Input text.
        
    Returns:
        List of non-empty sentences.
    """
    sentences = re.split(r'[.!?]+', text)
    return [s.strip() for s in sentences if s.strip()]


def count_words(text: str) -> WordCountResult:
    """Count the number of words in text.
    
    Args:
        text: Input text to analyze.
        
    Returns:
        Dictionary with word count.
    """
    words = _extract_words(text)
    return {'count': len(words)}


def count_sentences(text: str) -> SentenceCountResult:
    """Count the number of sentences in text.
    
    Args:
        text: Input text to analyze.
        
    Returns:
        Dictionary with sentence count.
    """
    sentences = _extract_sentences(text)
    return {'count': len(sentences)}


def find_longest_word(text: str) -> LongestWordResult:
    """Find the longest word in text and its length.
    
    Args:
        text: Input text to analyze.
        
    Returns:
        Dictionary with longest word and its length.
    """
    words = re.findall(r'\b\w+\b', text)
    if words:
        longest = max(words, key=len)
        return {'word': longest, 'length': len(longest)}
    return {'word': '', 'length': 0}


def analyze_sentiment(text: str) -> SentimentResult:
    """Perform simple sentiment analysis on text.
    
    Uses predefined positive and negative word lists to determine sentiment.
    
    Args:
        text: Input text to analyze.
        
    Returns:
        Dictionary with sentiment analysis results.
    """
    positive_words = {
        'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
        'love', 'like', 'awesome', 'perfect', 'best', 'happy', 'joy',
        'brilliant', 'outstanding', 'superb', 'marvelous', 'terrific'
    }
    negative_words = {
        'bad', 'terrible', 'awful', 'horrible', 'hate', 'dislike', 'worst',
        'poor', 'sad', 'angry', 'disappointed', 'frustrated', 'annoying',
        'disgusting', 'dreadful', 'lousy', 'pathetic', 'useless'
    }
    
    words = _extract_words(text)
    positive_count = sum(1 for word in words if word in positive_words)
    negative_count = sum(1 for word in words if word in negative_words)
    
    if positive_count > negative_count:
        sentiment = 'positive'
    elif negative_count > positive_count:
        sentiment = 'negative'
    else:
        sentiment = 'neutral'
    
    return {
        'sentiment': sentiment,
        'positive_words': positive_count,
        'negative_words': negative_count,
        'total_words_analyzed': len(words)
    }


def analyze_text(text: str, **options: Any) -> Dict[str, Any]:
    """Analyze text based on specified analysis options.
    
    This is the main interface function that coordinates different analysis
    functions based on the provided options.
    
    Args:
        text: The input text to analyze.
        **options: Analysis options with boolean values:
            - count_words (bool): Count words. Defaults to True.
            - count_sentences (bool): Count sentences. Defaults to True.
            - find_longest_word (bool): Find longest word. Defaults to True.
            - sentiment_simple (bool): Analyze sentiment. Defaults to True.
    
    Returns:
        Dictionary containing results for enabled analyses only.
        
    Raises:
        TypeError: If text is not a string.
        
    Example:
        >>> text = "Hello world! This is a great day."
        >>> result = analyze_text(text, count_words=True, sentiment_simple=False)
        >>> result['word_count']
        {'count': 6}
    """
    # Validate input
    text = _validate_text(text)
    
    # Set default options
    defaults = {
        'count_words': True,
        'count_sentences': True,
        'find_longest_word': True,
        'sentiment_simple': True,
    }
    
    # Merge user options with defaults
    analysis_options = {**defaults, **options}
    
    results = {}
    
    # Perform analyses based on options
    if analysis_options.get('count_words', False):
        results['word_count'] = count_words(text)
    
    if analysis_options.get('count_sentences', False):
        results['sentence_count'] = count_sentences(text)
    
    if analysis_options.get('find_longest_word', False):
        results['longest_word'] = find_longest_word(text)
    
    if analysis_options.get('sentiment_simple', False):
        results['sentiment'] = analyze_sentiment(text)
    
    return results
