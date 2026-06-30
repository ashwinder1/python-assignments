# PART 3 — Session Validation Logic

# Detect:

# Users who logged in twice without logging out

# Users who logged out without logging in

# This introduces:

# State tracking

# Boolean flags

# Dictionary-based state management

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
        print(user, action)
        
        # initialize the state for each user
        if user not in user_state:
            user_state[user] = False
        
        # for login action
        if action == "LOGIN":
            if user_state[user] == True:
                errors.append(f"{user} double login detected")
            else:
                user_state[user] = True
                print("Logged in successfully")
                
        # for logout action
        elif action == "LOGOUT":
            if user_state[user] == False:
                errors.append(f"{user} logout without login detected")
            else:
                user_state[user] = False
                print("Logged out successfully")

session_validation(cleaned_logs)