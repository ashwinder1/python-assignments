# The yield keyword in Python is used to create generator functions, 
# which produce a sequence of values one at a time, 
# rather than computing them all at once and returning them in a list.
# This process, known as lazy evaluation, is highly memory efficient, 
# especially for large or infinite sequences of data.

# without generator
def fetch_lines(filename):
    with open(filename, 'r') as file:
        lines = []
        for line in file:
            lines.append(line)
        return lines

zen = fetch_lines('zenofpython.txt')
print(zen)

# with generator
def fetch_lines(filename):
    with open(filename, 'r') as file:
        lines = []
        for line in file:
            yield line

zen = fetch_lines('zenofpython.txt')
print(next(zen))
# Note: once we get the line and move to the next line
# the previous line is erased from the memory and not stored
# so to get the line again, we will need to call the generator function
