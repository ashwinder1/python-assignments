# Most Frequent Action

# Write a function:

    # def most_frequent_action(cleaned_logs):

# Requirements:

    # Count occurrences of each action

    # Return the single most frequent action

    # If tie → choose alphabetically first

# Example return:

    # "VIEW_PRODUCT"

# Concepts being trained:

    # Counter

    # sorted() with lambda again

    # tie-breaking logic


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

from collections import Counter

def most_frequent_action(cleaned_logs):

    action_counts = Counter()

    for log in cleaned_logs:
        action = log["action"]
        action_counts[action] += 1

    sorted_actions = sorted(
        action_counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    return sorted_actions[0][0]

print("Most frequent action:", most_frequent_action(cleaned_logs))