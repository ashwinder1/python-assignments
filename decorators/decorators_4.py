# Logging Decorator

# Create a decorator with an argument that prints a custom message before running a function.

# Usage should look like:

    # @log("Starting calculation...")
    # def multiply(a, b):
    #     return a * b

# Expected output:

    # Starting calculation...
    # Result: 12

def log(message):

    def log_internal(func):

        def wrapper(*args, **kwargs):
            
            result = func(*args, **kwargs)

            return result
        
        return wrapper
    
    print(message)
    
    return log_internal


@log("Starting calculation...")
def multiply(a,b):
    return a * b

print("Result: ", multiply(4,5))