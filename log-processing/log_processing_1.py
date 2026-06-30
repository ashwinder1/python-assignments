# PART 1 — Parse & Clean
# It should:

# Ignore invalid entries

# Split each log properly

# Return structured data like:

# [
#   {
#     "timestamp": datetime_object,
#     "user": "user_1",
#     "action": "LOGIN"
#   }
# ]

# You MUST use:

# datetime.strptime

# try/except

# .split()

# .strip()

from datetime import datetime

logs = [
    "2026-02-01 10:15:32 | user_1 | LOGIN",
    "2026-02-01 10:17:10 | user_2 | LOGIN",
    "2026-02-01 10:20:55 | user_1 | VIEW_PRODUCT",
    "2026-02-01 10:25:12 | user_1 | LOGOUT",
    "2026-02-01 10:30:01 | user_3 | LOGIN",
    "2026-02-01 10:32:44 | user_2 | VIEW_PRODUCT",
    "2026-02-01 10:35:21 | user_2 | LOGOUT",
    "2026-02-01 10:40:00 | user_3 | LOGIN",   # duplicate login
    "INVALID LOG ENTRY"
]

def parse_logs(logs):
    cleaned_logs = []
    for entry in logs:
        try:
            
            parts = entry.split("|")

            if len(parts) != 3:
                continue

            timestamp, user, action = [p.strip() for p in parts]

            VALID_ACTIONS = {"LOGIN", "LOGOUT", "VIEW_PRODUCT"}

            if action not in VALID_ACTIONS:
                continue

            user_logs = {
                "timestamp": datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S"),
                "user": user,
                "action": action
            }
            cleaned_logs.append(user_logs)

        except ValueError:
            continue
    
    return cleaned_logs

print(parse_logs(logs))