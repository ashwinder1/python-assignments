# User Session Duration

# Now difficulty increases.

# For each user:

# Goal:
    # Calculate total logged-in time per user.

    # LOGIN → start timer

    # LOGOUT → end timer

    # Sum durations

# Return:

    # alice → 1250 seconds
    # bob → 300 seconds

# Concepts:

    # datetime subtraction

    # state tracking with timestamps

    # accumulating durations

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

# Calculate total logged-in time per user.
def user_session_durations(cleaned_logs):
   
    active_sessions = {}
    session_duration = {}
    
    try:
        for log in cleaned_logs:
            user_time = log["timestamp"]
            action = log["action"]
            user = log["username"]
            
            if action == "LOGIN":
                if user not in active_sessions:
                    active_sessions[user] = user_time
                    
            elif action == "LOGOUT":
                if user in active_sessions:
                    duration = (user_time - active_sessions[user]).total_seconds()
                    session_duration[user] = session_duration.get(user, 0) + duration
                    active_sessions.pop(user)
                    
    except ValueError as e:
        print(e)
    
    return session_duration
    
print(user_session_durations(cleaned_logs))

    