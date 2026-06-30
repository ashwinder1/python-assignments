# Reporting Function

# Your reporting function should:

# Use the results from:

# Counter (actions per action)

# defaultdict (actions per user)

# Session validation errors (from Part 3)

# And print something structured like:

    # === ACTION SUMMARY ===
    # LOGIN: 10
    # LOGOUT: 8
    # VIEW_PRODUCT: 25

    # === USER ACTIVITY ===
    # alice: 5 actions
    # bob: 3 actions

    # === SESSION ERRORS ===
    # alice double login
    # bob logout without login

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
# print(cleaned_logs)


def session_validation(cleaned_logs):
    # state tracking with dictionary
    user_state = {}
    
    # Collect errors in a list
    errors = []
    
    for log in cleaned_logs:
        user = log["username"]
        action = log["action"]
        # print(user, action)
        
        # initialize the state for each user
        if user not in user_state:
            user_state[user] = False
        
        # for login action
        if action == "LOGIN":
            if user_state[user] == True:
                errors.append(f"{user} double login detected")
            else:
                user_state[user] = True
                # print("Logged in successfully")
                
        # for logout action
        elif action == "LOGOUT":
            if user_state[user] == False:
                errors.append(f"{user} logout without login detected")
            else:
                user_state[user] = False
                # print("Logged out successfully")
        
    return errors
# session_validation(cleaned_logs)

from collections import defaultdict, Counter
def aggregate_logs(cleaned_logs):
    
    actions_per_user = defaultdict(int)
    actions_per_action = Counter()
    
    for log in cleaned_logs:
        user = log["username"]
        action = log["action"]
        
        # Count actions per user
        actions_per_user[user] += 1
        
        # Count per action type
        actions_per_action[action] += 1

    # Find most active user
    most_active_user = max(actions_per_user, key=actions_per_user.get)
    
    # print("Total actions per user:", actions_per_user)
    # print("Total actions per action type:", actions_per_action)
    # print("Most Active User:", most_active_user, 
    #       f"({actions_per_user[most_active_user]} actions)")
    
    return actions_per_user, actions_per_action, most_active_user
    
def generate_report(cleaned_logs):
    
    count_actions = defaultdict(int)
        
    for log in cleaned_logs:
        user = log["username"]
        action = log["action"]
        
        count_actions[action] += 1
    
    print("=== ACTION SUMMARY ===")
    print(f"LOGIN: {count_actions["LOGIN"]}")
    print(f"LOGOUT: {count_actions["LOGOUT"]}")
    print(f"VIEW_PRODUCT: {count_actions["VIEW_PRODUCT"]} \n")
    
    actions_per_user, actions_per_action, most_active_user = aggregate_logs(cleaned_logs)
    
    print("=== USER ACTIVITY ===")
    for user in actions_per_user:
        print(f"{user} : {actions_per_user[user]} actions \n")
    
    errors = session_validation(cleaned_logs)
    
    print("=== SESSION ERRORS ===")
    print(*errors)

generate_report(cleaned_logs)
    