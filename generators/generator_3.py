# we introduce an important generator behavior:

# Generators remember their state between yields.

# Example idea:

# yield 1
# pause
# resume
# yield 2
# pause
# resume
# yield 3

def user_event_stream(events):
    for e in events:
        yield e

events = ["LOGIN", "VIEW_PRODUCT", "ADD_TO_CART", "LOGOUT"]
stream = user_event_stream(events)
print(next(stream))
print(next(stream))
print(next(stream))


# Key Concept You Just Demonstrated

# Generators pause and remember their state.

# Execution flow internally looks like:
# Each next() call:

# resume generator → yield next value → pause again

    # yield LOGIN  → pause
    # resume
    # yield VIEW_PRODUCT → pause
    # resume
    # yield ADD_TO_CART → pause

# This is why generators are powerful for:

# log streaming

# file processing

# APIs returning large datasets

# data pipelines