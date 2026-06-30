# Generators Assignment 3 (Realistic Use Case)

# Now we simulate processing large log files.

# Instead of loading everything into memory, we stream logs one by one.

# Create a generator:

# def filter_log_actions(logs, action_type):

# Input example:

# logs = [
#     {"user": "alice", "action": "LOGIN"},
#     {"user": "bob", "action": "VIEW_PRODUCT"},
#     {"user": "alice", "action": "LOGOUT"},
#     {"user": "bob", "action": "LOGIN"}
# ]

# Goal:

# Yield only logs matching the requested action.

# Example usage:

# for log in filter_log_actions(logs, "LOGIN"):
#     print(log)

# Expected output:

# {'user': 'alice', 'action': 'LOGIN'}
# {'user': 'bob', 'action': 'LOGIN'}

logs = [
    {"user": "alice", "action": "LOGIN"},
    {"user": "bob", "action": "VIEW_PRODUCT"},
    {"user": "alice", "action": "LOGOUT"},
    {"user": "bob", "action": "LOGIN"}
]

def filter_log_actions(logs, action_type):
    for entry in logs:
        if entry["action"] == action_type:
            yield entry

for log in filter_log_actions(logs, "LOGIN"):
    print(log)
