# Assignment 1

# Goal

    # Understand how decorators work internally before using @.

# You must first understand:

    # function -> wrapped by another function

# Build a Timing Wrapper

# Write a function that measures execution time of another function.

# Example usage:

    # timed_function = measure_time(some_function)
    # timed_function()

# Output example:

    # Execution time: 0.0021 seconds

import time

def slow_function():
    time.sleep(1)


# a decorator must return another function
def measure_time(slow_function):
 
    def wrapper():
        # start time
        start_time = time.time()
        
        slow_function()

         # end time
        end_time = time.time()
        
        time_duration = end_time - start_time
    
        print(f"Execution time: {time_duration:.2f} second")
    
    return wrapper

timed = measure_time(slow_function)

timed()

