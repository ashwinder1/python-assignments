# Write a program with:

# 1️⃣ The decorator
# def measure_time(func):

# 2️⃣ A decorated function

# Example:
    # @measure_time
    # def slow_multiply(a, b):
import time

def measure_time(func):
    def wrapper(*args, **kwargs):

        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()
        
        time_duration = end_time - start_time
    
        print(f"Execution time: {time_duration:.2f} second")

        return result
    
    return wrapper

@measure_time
def slow_multiply(a, b):
    time.sleep(1)
    return a * b

print(slow_multiply(4,5))