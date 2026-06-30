# Create a generator function:

# def generate_log_ids(n):
# It should produce numbers:

# 1
# 2
# 3
# ...
# n

# Using yield, not return.

def generate_log_ids(n):
    for i in range(1, n+1):
        yield i

for log_id in generate_log_ids(5):
    print(log_id)