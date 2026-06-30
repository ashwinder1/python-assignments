# Problem Statement

# Using cleaned_logs, implement the following:

# PART 1 — Most Active Users (Sorted)

    # Return users sorted by:

    # Highest number of actions

    # If tie → alphabetical order

# Expected output style:

    # alice → 10 actions
    # bob → 7 actions
    # charlie → 7 actions

# Concepts:

    # > sorted(dictionary.items(), key=...)

    # > tuple sorting

    # > lambda

# ⚠ Rules

# No global variables

# Separate functions for each part

# Clean return values (no printing inside logic)

# We build analytical functions


logs = [
    "2026-02-01 10:15:32 | alice | LOGIN",
    "2026-02-01 10:17:10 | bob | LOGIN",
    "2026-02-01 10:20:55 | alice | VIEW_PRODUCT",
    "2026-02-01 10:25:12 | alice | LOGOUT",
    "2026-02-01 10:30:01 | charlie | LOGIN",
    "2026-02-01 10:30:01 | charlie | VIEW_PRODUCT",
    "2026-02-01 10:32:44 | bob | VIEW_PRODUCT",
    "2026-02-01 10:35:21 | bob | LOGOUT",
    "2026-02-01 10:40:00 | charlie | LOGIN", # duplicate login
    "2026-02-01 10:40:00 | bob | LOGOUT",
    "INVALID LOG ENTRY"
]

from datetime import datetime

def parse_logs(logs):
      
    cleaned_logs = []
    
    for part in logs:
        log_record = part.split("|")
        
        if len(log_record) != 3:
            continue
     
        timestamp, user_name, action = [l.strip() for l in log_record]
        
        VALID_ACTIONS = {"LOGIN", "LOGOUT", "VIEW_PRODUCT"}
        
        if action not in VALID_ACTIONS:
            continue
        
        user_logs = {
            "timestamp": datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S"),
            "username": user_name,
            "action": action
        }
        
        cleaned_logs.append(user_logs)
    
    return cleaned_logs

cleaned_logs = parse_logs(logs)

from collections import defaultdict

def most_active_users(cleaned_logs):
        
    actions_per_user = defaultdict(int)
    
    for log in cleaned_logs:
        user = log["username"]
        
        actions_per_user[user] = actions_per_user[user] + 1
    
    sorted_users = sorted(actions_per_user.items(), key=lambda u: (-u[1], u[0]))
        
    return sorted_users

for user, count in most_active_users(cleaned_logs):
    print(f"{user} -> {count} actions")