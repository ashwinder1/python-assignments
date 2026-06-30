
# PART 2 — Activity Aggregation

# From parsed logs:

# Count total actions per user

# Count total actions per action type

# Find most active user

# You MUST use:

# defaultdict

# Counter

# max() with key=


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

cleaned_logs = parse_logs(logs)
    
def aggregate_logs_1(cleaned_logs):
    
    actions_per_user = {}
    actions_per_action = {}
    
    for log in cleaned_logs:
        user = log["user"]
        action = log["action"]
        
        # Count actions per user
        actions_per_user[user] = actions_per_user.get(user, 0) + 1
        
        # Count per action type
        actions_per_action[action] = actions_per_action.get(action, 0) + 1

    # Find most active user
    most_active_user = max(actions_per_user, key=actions_per_user.get)
    
    print("Total actions per user:", actions_per_user)
    print("Total actions per action type:", actions_per_action)
    print("Most Active User:", most_active_user, 
          f"({actions_per_user[most_active_user]} actions)")
    


from collections import defaultdict, Counter

def aggregate_logs_2(cleaned_logs):
    
    actions_per_user = defaultdict(int)
    actions_per_action = Counter()
    
    for log in cleaned_logs:
        actions_per_user[log["user"]] += 1
        actions_per_action[log["action"]] += 1

    most_active_user = max(actions_per_user, key=actions_per_user.get)

    print("Total actions per user:", dict(actions_per_user))
    print("Total actions per action type:", dict(actions_per_action))
    print("Most Active User:", most_active_user)
    


