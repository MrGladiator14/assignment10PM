import time
import functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} execution time: {end_time - start_time}s")
        return result
    return wrapper

def logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned: {result}")
        return result
    return wrapper

def retry(max_attempts=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise e
        return wrapper
    return decorator

# Test functions to demonstrate decorators

@timer
def slow_function(n):
    """Function that takes time to execute"""
    time.sleep(n)
    return f"Slept for {n} seconds"

@logger
def add_numbers(a, b):
    """Simple addition function with logging"""
    return a + b

@retry(max_attempts=3)
def unreliable_function(success_rate=0.3):
    """Function that may fail and needs retry"""
    import random
    if random.random() < success_rate:
        return "Success!"
    else:
        raise ValueError("Random failure occurred")

@timer
@logger
def complex_calculation(x, y, operation="multiply"):
    """Function with multiple decorators"""
    if operation == "multiply":
        return x * y
    elif operation == "add":
        return x + y
    else:
        return x - y

@retry(max_attempts=2)
@timer
def sometimes_fails_calculation(divisor):
    """Function that combines retry and timer decorators"""
    if divisor == 0:
        raise ValueError("Cannot divide by zero")
    return 100 / divisor

if __name__ == "__main__":
    print("=== Testing Decorators ===\n")
    
    print("1. Testing @timer decorator:")
    result1 = slow_function(0.5)
    print(f"Result: {result1}\n")
    
    print("2. Testing @logger decorator:")
    result2 = add_numbers(5, 7)
    print(f"Result: {result2}\n")
    
    print("3. Testing @retry decorator:")
    try:
        result3 = unreliable_function(0.5)
        print(f"Result: {result3}\n")
    except Exception as e:
        print(f"Failed after retries: {e}\n")
    
    print("4. Testing multiple decorators (@timer and @logger):")
    result4 = complex_calculation(4, 5, "multiply")
    print(f"Result: {result4}\n")
    
    print("5. Testing @retry and @timer together:")
    try:
        result5 = sometimes_fails_calculation(2)
        print(f"Result: {result5}\n")
    except Exception as e:
        print(f"Failed: {e}\n")
    
    print("6. Testing retry scenario (division by zero):")
    try:
        result6 = sometimes_fails_calculation(0)
        print(f"Result: {result6}\n")
    except Exception as e:
        print(f"Failed as expected: {e}\n")