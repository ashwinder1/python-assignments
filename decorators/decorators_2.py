# Now we introduce arguments passing.

# Current decorator breaks if function has parameters.

# Example:

    # def add(a, b):
    #     return a + b

# Your decorator will crash.

# You must support:

    # timed_add = measure_time(add)
    # timed_add(3, 5)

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

def add(a,b):
    time.sleep(0.5)
    return a + b

timed_add = measure_time(add)
timed_add(3,5)
# This all can be written with the decorator syntactic sugar
# @measure_time
# def add(a,b):
#     time.sleep(0.5)
#     return a + b


# The wrapper function is what actually adds the extra behavior around the original function.

# The decorator’s job is simply to create and return that wrapper.