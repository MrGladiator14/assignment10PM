"""Text analysis module with comprehensive text processing capabilities.

This module provides a single function `analyze_text` that can perform various
text analyses including word counting, sentence counting, finding the longest
word, and simple sentiment analysis.
"""

import re
from typing import Any, Dict, Optional


def analyze_text(text: str, *args, **options) -> Dict[str, Any]:
    """Analyze text based on specified analysis options.
    
    This function performs various text analyses based on the provided options.
    By default, all analyses are enabled unless explicitly set to False.
    
    Args:
        text: The input text to analyze.
        *args: Additional positional arguments (currently unused).
        **options: Keyword arguments for analysis options:
            - count_words (bool): Whether to count words. Defaults to True.
            - count_sentences (bool): Whether to count sentences. Defaults to True.
            - find_longest_word (bool): Whether to find the longest word. Defaults to True.
            - sentiment_simple (bool): Whether to perform simple sentiment analysis. Defaults to True.
    
    Returns:
        A dictionary containing the results of the requested analyses.
        Keys will only be included for enabled analyses.
        
    Example:
        >>> text = "Hello world! This is a great day."
        >>> result = analyze_text(text, count_words=True, sentiment_simple=False)
        >>> print(result['word_count'])
        6
    """
    # Set default values for all options to True
    analysis_options = {
        'count_words': options.get('count_words', True),
        'count_sentences': options.get('count_sentences', True),
        'find_longest_word': options.get('find_longest_word', True),
        'sentiment_simple': options.get('sentiment_simple', True),
    }
    
    results = {}
    
    # Word count analysis
    if analysis_options['count_words']:
        words = re.findall(r'\b\w+\b', text.lower())
        results['word_count'] = len(words)
    
    # Sentence count analysis
    if analysis_options['count_sentences']:
        # Simple sentence detection using punctuation
        sentences = re.split(r'[.!?]+', text)
        # Filter out empty strings and strip whitespace
        sentences = [s.strip() for s in sentences if s.strip()]
        results['sentence_count'] = len(sentences)
    
    # Longest word analysis
    if analysis_options['find_longest_word']:
        words = re.findall(r'\b\w+\b', text)
        if words:
            longest_word = max(words, key=len)
            results['longest_word'] = {
                'word': longest_word,
                'length': len(longest_word)
            }
        else:
            results['longest_word'] = {
                'word': '',
                'length': 0
            }
    
    # Simple sentiment analysis
    if analysis_options['sentiment_simple']:
        # Simple positive and negative word lists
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
        
        words = re.findall(r'\b\w+\b', text.lower())
        positive_count = sum(1 for word in words if word in positive_words)
        negative_count = sum(1 for word in words if word in negative_words)
        
        # Determine sentiment based on word counts
        if positive_count > negative_count:
            sentiment = 'positive'
        elif negative_count > positive_count:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        results['sentiment'] = {
            'sentiment': sentiment,
            'positive_words': positive_count,
            'negative_words': negative_count,
            'total_words_analyzed': len(words)
        }
    
    return results
