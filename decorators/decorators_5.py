# creating a decorator with an argument that checks user permissions before allowing a function to run.

# The Goal

# We want something like this:

    # @require_role("admin")
    # def delete_user():
    #     print("User deleted")

# And we simulate the current user:

    # current_role = "user"

# If the role is not "admin", the function should not execute.

# Expected output:

    # Access denied

from functools import wraps

current_role = "user"

def require_role(role):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            if current_role != role:
                print("Access denied")
                return
            
            return func(*args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def delete_user():
    print("User deleted")


delete_user()

# require_role("admin")
#         ↓
# returns decorator
#         ↓
# decorator(delete_user)
#         ↓
# returns wrapper
#         ↓
# delete_user → wrapper